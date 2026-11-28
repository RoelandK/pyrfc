"""
pl20_symbol_audit.py - diff the SAP NetWeaver RFC SDK 7.50 PL20 public API
against every C symbol PyRFC binds.

Why this exists
---------------
PyRFC is a Cython binding over the proprietary SAP NW RFC SDK C library.  The
binary is not redistributable, so nobody can rebuild PyRFC against a new SDK
patch level without an S-user account.  The *header* however is published as
Doxygen HTML in the public PL20 documentation bundle:

  https://support.sap.com/content/dam/support/en_us/library/ssp/products/connectors/nwrfcsdk/sap_nwrfcsdk_750_20_documentation.zip

This tool extracts the documented API surface from that bundle and compares it,
symbol by symbol, with what ``src/pyrfc/csapnwrfc.pxd`` declares.  It answers
"would PyRFC still compile and behave correctly against PL20?" without the SDK.

Usage
-----
    python tools/pl20_symbol_audit.py --doc-html <extracted>/html --format md
    python tools/pl20_symbol_audit.py --doc-html <extracted>/html --format json

It can also emit the stub headers used by the ``stub-sdk`` build check:

    python tools/pl20_symbol_audit.py --doc-html <extracted>/html \
        --emit-stub stub/
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PXD = REPO_ROOT / "src" / "pyrfc" / "csapnwrfc.pxd"
PYX = REPO_ROOT / "src" / "pyrfc" / "_cyrfc.pyx"


# ---------------------------------------------------------------------------
# Doxygen source view -> plain C header text
# ---------------------------------------------------------------------------
def doxygen_source_to_text(html_path: Path) -> str:
    """Turn a Doxygen ``*_source.html`` page back into plain header text."""
    src = html_path.read_text(encoding="utf-8", errors="replace")
    lines = []
    for m in re.finditer(r'<div class="line">(.*?)</div>', src, re.S):
        frag = re.sub(r'<span class="lineno">.*?</span>', "", m.group(1), flags=re.S)
        frag = re.sub(r"<[^>]+>", "", frag)
        frag = html.unescape(frag).replace("\xa0", " ")
        lines.append(frag.rstrip())
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# A deliberately small C header reader (enough for sapnwrfc.h)
# ---------------------------------------------------------------------------
_COMMENT_RE = re.compile(r"/\*.*?\*/|//[^\n]*", re.S)


def strip_comments(text: str) -> str:
    return _COMMENT_RE.sub("", text)


def split_top_level(text: str, sep: str = ",") -> list[str]:
    """Split on *sep* ignoring separators inside (), [], {}."""
    out, depth, cur = [], 0, []
    for ch in text:
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        if ch == sep and depth == 0:
            out.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    tail = "".join(cur)
    if tail.strip():
        out.append(tail)
    return out


def normalise_type(t: str) -> str:
    t = re.sub(r"\bSAP_API\b|\bDECL_EXP\b", "", t)
    t = re.sub(r"\s+", " ", t).strip()
    # canonical spacing around '*' so pxd/C compare cleanly
    t = re.sub(r"\s*\*\s*", "*", t)
    t = re.sub(r"\s+", " ", t)
    return t


def strip_param_name(param: str) -> str:
    """`RFC_ERROR_INFO *errorInfo` -> `RFC_ERROR_INFO*`."""
    p = normalise_type(param)
    if not p or p == "void":
        return "void"
    # drop trailing identifier, keeping array suffixes
    m = re.match(r"^(.*?)([A-Za-z_]\w*)\s*((?:\[\s*\d*\s*\])*)$", p)
    if not m:
        return p
    head, _name, dims = m.groups()
    head = head.strip()
    if head and not head.endswith("*"):
        head = head.rstrip()
    return (head + dims).strip()


def canonical(type_str: str, typedefs: dict, depth: int = 0) -> str:
    """Resolve typedefs and drop const so that equivalent spellings compare equal.

    ``RFC_INT*`` and ``int*``, ``SAP_UC const*`` and ``SAP_UC*``, and
    ``RFC_SERVER_HANDLE`` and ``RFC_CONNECTION_HANDLE`` all normalise to the
    same string.  This is what lets the audit separate cosmetic qualifier
    churn from real ABI/type changes.
    """
    t = normalise_type(type_str)
    t = re.sub(r"\bconst\b", "", t)
    t = re.sub(r"\s*\*\s*", "*", t)
    t = re.sub(r"\s+", " ", t).strip()
    if depth > 8:
        return t
    m = re.fullmatch(r"([A-Za-z_]\w*)(\**)((?:\[[^\]]*\])*)", t)
    if m and m.group(1) in typedefs:
        base = canonical(typedefs[m.group(1)], typedefs, depth + 1)
        return f"{base}{m.group(2)}{m.group(3)}".strip()
    return t


def parse_struct_body(body: str) -> list[dict]:
    fields = []
    for raw in split_top_level(body, ";"):
        decl = raw.strip()
        if not decl or decl.startswith("#"):
            continue
        spaced = re.sub(r"\s*\*\s*", " * ", decl)
        m = re.match(
            r"^(?P<type>.+?)\s*(?P<name>[A-Za-z_]\w*)\s*"
            r"(?P<dims>(?:\[\s*[^\]]*\s*\])*)$",
            spaced,
            re.S,
        )
        if not m:
            fields.append({"raw": decl, "type": "", "name": "", "dims": ""})
            continue
        fields.append(
            {
                "type": normalise_type(m.group("type")),
                "name": m.group("name"),
                "dims": re.sub(r"\s+", "", m.group("dims")),
            }
        )
    return fields


def parse_header(text: str) -> dict:
    """Parse a C header (or a Cython .pxd) into functions/structs/enums/defines."""
    text = strip_comments(text)
    out = {"functions": {}, "structs": {}, "enums": {}, "typedefs": {}, "defines": {}}

    for m in re.finditer(r"^\s*#\s*define\s+(\w+)\s+(.+)$", text, re.M):
        out["defines"][m.group(1)] = m.group(2).strip()

    # struct definitions: typedef struct _X { ... } X;   |   struct _X { ... };
    tag_to_alias = {
        m.group(1): m.group(2)
        for m in re.finditer(r"typedef\s+struct\s+(\w+)\s+(\w+)\s*;", text)
    }
    for m in re.finditer(
        r"typedef\s+struct\s+(\w+)\s*\{(.*?)\}\s*(\w+)\s*;", text, re.S
    ):
        out["structs"][m.group(3)] = parse_struct_body(m.group(2))
        tag_to_alias[m.group(1)] = m.group(3)
    for m in re.finditer(r"(?<!typedef )struct\s+(\w+)\s*\{(.*?)\}\s*;", text, re.S):
        tag = m.group(1)
        name = tag_to_alias.get(tag, tag)
        out["structs"].setdefault(name, parse_struct_body(m.group(2)))

    # enums: typedef enum _X { ... } X;  and  typedef enum { ... } X;
    for m in re.finditer(
        r"typedef\s+enum\s*(?:_\w+)?\s*\{(.*?)\}\s*(\w+)\s*;", text, re.S
    ):
        name, body = m.group(2), m.group(1)
        entries = []
        for item in split_top_level(body, ","):
            item = item.strip()
            if not item:
                continue
            if "=" in item:
                k, v = item.split("=", 1)
                entries.append({"name": k.strip(), "value": v.strip()})
            else:
                entries.append({"name": item, "value": None})
        out["enums"][name] = entries

    # function declarations: <ret> NAME(params);
    for m in re.finditer(
        r"((?:\bDECL_EXP\b|\bSAP_API\b|[A-Za-z_][\w\s\*]*?))\b(Rfc\w+)\s*\((.*?)\)\s*;",
        text,
        re.S,
    ):
        ret = normalise_type(m.group(1))
        ret = re.sub(r"\b(SAP_API|DECL_EXP)\b", "", ret).strip()
        ret = re.sub(r"\s+", " ", ret).strip()
        params = [strip_param_name(p) for p in split_top_level(m.group(3))]
        params = [p for p in params if p]
        out["functions"][m.group(2)] = {"ret": ret, "params": params}

    # simple typedefs: typedef <type> NAME;   |  typedef <type> NAME[dim];
    for m in re.finditer(
        r"typedef\s+([A-Za-z_][\w\s\*]*?)\s+(\w+)\s*(\[[^\]]*\])?\s*;", text
    ):
        base = normalise_type(m.group(1))
        if base in {"struct", "enum"} or base.startswith("struct "):
            continue
        out["typedefs"][m.group(2)] = base + (m.group(3) or "")

    return out


# ---------------------------------------------------------------------------
# Cython pxd reader
# ---------------------------------------------------------------------------
def parse_pxd(text: str) -> dict:
    text = strip_comments(text)
    out = {"functions": {}, "structs": {}, "enums": {}, "typedefs": {}, "defines": {}}
    lines = text.splitlines()

    # Cython has no closing delimiter for a ctypedef struct/enum block. Consume
    # the more-indented lines following the declaration instead of using a
    # lookahead: the old lookahead stopped at the first field whose type began
    # with SAP_/RFC_, which made every struct and enum look empty.
    for i, line in enumerate(lines):
        struct = re.match(r"^(\s*)ctypedef\s+struct\s+(\w+)\s*:\s*$", line)
        enum = re.match(r"^(\s*)ctypedef\s+enum\s*(\w*)\s*:\s*$", line)
        if not struct and not enum:
            continue
        base_indent = len((struct or enum).group(1))
        j = i + 1
        body = []
        while j < len(lines):
            candidate = lines[j]
            if (
                candidate.strip()
                and len(candidate) - len(candidate.lstrip()) <= base_indent
            ):
                break
            body.append(candidate)
            j += 1

        if struct:
            fields = []
            for raw in body:
                declaration = raw.split("#", 1)[0].strip()
                if not declaration:
                    continue
                declaration = re.sub(r"\s*\*\s*", " * ", declaration)
                mm = re.match(r"^(.+?)\s+(\w+)\s*(\[[^\]]*\])?$", declaration)
                if mm:
                    fields.append(
                        {
                            "type": normalise_type(mm.group(1)),
                            "name": mm.group(2),
                            "dims": (mm.group(3) or "").replace(" ", ""),
                        }
                    )
            out["structs"][struct.group(2)] = fields
        else:
            name = enum.group(2) or "<anonymous>"
            entries = []
            for raw in body:
                declaration = raw.split("#", 1)[0].strip()
                if not declaration:
                    continue
                key = declaration.split("=")[0].strip()
                if re.match(r"^[A-Za-z_]\w*$", key):
                    entries.append({"name": key, "value": None})
            out["enums"].setdefault(name, []).extend(entries)

    # ctypedef scalar/array aliases. Normalise pointer spacing first, because
    # Cython commonly writes ``ctypedef void *HANDLE`` with no space after '*'.
    for raw in lines:
        declaration = raw.split("#", 1)[0].strip()
        if not declaration.startswith("ctypedef ") or declaration.startswith(
            ("ctypedef struct", "ctypedef enum")
        ):
            continue
        if '"' in declaration or "(*" in declaration:
            continue
        spaced = re.sub(r"\s*\*\s*", " * ", declaration)
        match = re.match(r"ctypedef\s+(.+?)\s+(\w+)\s*$", spaced)
        if match:
            out["typedefs"][match.group(2)] = normalise_type(match.group(1))

    # extern function declarations (may be multi-line, end at newline)
    for m in re.finditer(
        r"^[ \t]*((?:[A-Za-z_]\w*[ \t\*]+)+)(Rfc\w+)\s*\((.*?)\)[ \t]*(?:nogil|gil)?[ \t]*$",
        text,
        re.M | re.S,
    ):
        ret = normalise_type(m.group(1))
        params = [strip_param_name(p) for p in split_top_level(m.group(3))]
        params = [p for p in params if p]
        out["functions"][m.group(2)] = {"ret": ret, "params": params}

    return out


# ---------------------------------------------------------------------------
# Diff
# ---------------------------------------------------------------------------
def diff(pyrfc: dict, pl20: dict) -> dict:
    # Merge the typedef tables: PL20 is authoritative for SDK types, the .pxd
    # supplies anything PyRFC declares itself (SAP_UC, RFC_TID, ...).
    typedefs = {**pyrfc["typedefs"], **pl20["typedefs"]}

    def c(t: str) -> str:
        return canonical(t, typedefs)

    report: dict = {
        "functions": [],
        "structs": [],
        "enums": [],
        "unused_pl20_functions": [],
    }

    for name, decl in sorted(pyrfc["functions"].items()):
        ref = pl20["functions"].get(name)
        if ref is None:
            report["functions"].append(
                {
                    "symbol": name,
                    "status": "MISSING",
                    "pyrfc": decl,
                    "pl20": None,
                }
            )
            continue
        if decl["ret"] == ref["ret"] and decl["params"] == ref["params"]:
            status = "same"
        elif c(decl["ret"]) == c(ref["ret"]) and [c(p) for p in decl["params"]] == [
            c(p) for p in ref["params"]
        ]:
            status = "qualifier-only (ABI compatible)"
        else:
            status = "CHANGED"
        report["functions"].append(
            {
                "symbol": name,
                "status": status,
                "pyrfc": decl,
                "pl20": ref,
            }
        )

    for name, fields in sorted(pyrfc["structs"].items()):
        ref = pl20["structs"].get(name)
        if ref is None:
            report["structs"].append(
                {
                    "symbol": name,
                    "status": "MISSING",
                    "added": [],
                    "removed": [],
                }
            )
            continue
        p_map = {f["name"]: f for f in fields if f["name"]}
        r_map = {f["name"]: f for f in ref if f["name"]}
        added = [n for n in r_map if n not in p_map]
        removed = [n for n in p_map if n not in r_map]
        changed = [
            n
            for n in p_map
            if n in r_map
            and (
                c(p_map[n]["type"]) != c(r_map[n]["type"])
                or p_map[n]["dims"] != r_map[n]["dims"]
            )
        ]
        order_same = [n for n in r_map if n in p_map] == [
            n for n in p_map if n in r_map
        ]
        status = "same"
        if removed:
            status = "FIELDS REMOVED"
        elif added or changed or not order_same:
            status = "COMPATIBLE (additive/reordered)"
        report["structs"].append(
            {
                "symbol": name,
                "status": status,
                "added": [
                    {"name": n, "type": r_map[n]["type"], "dims": r_map[n]["dims"]}
                    for n in added
                ],
                "removed": removed,
                "changed": [
                    {
                        "name": n,
                        "pyrfc": p_map[n],
                        "pl20": r_map[n],
                    }
                    for n in changed
                ],
                "order_same": order_same,
            }
        )

    for name, entries in sorted(pyrfc["enums"].items()):
        ref = pl20["enums"].get(name)
        if ref is None:
            report["enums"].append(
                {
                    "symbol": name,
                    "status": "MISSING",
                    "added": [],
                    "removed": [],
                }
            )
            continue
        p_names = [e["name"] for e in entries]
        r_names = [e["name"] for e in ref]
        added = [n for n in r_names if n not in p_names]
        removed = [n for n in p_names if n not in r_names]
        status = "same"
        if removed:
            status = "ENUMERATORS REMOVED"
        elif added:
            status = "COMPATIBLE (additive)"
        report["enums"].append(
            {
                "symbol": name,
                "status": status,
                "added": added,
                "removed": removed,
                "order_same": [n for n in r_names if n in p_names]
                == [n for n in p_names if n in r_names],
            }
        )

    used = set(pyrfc["functions"])
    report["unused_pl20_functions"] = sorted(
        n for n in pl20["functions"] if n not in used
    )
    return report


# ---------------------------------------------------------------------------
# Stub emission
# ---------------------------------------------------------------------------
STUB_PREAMBLE = """\
/*
 * Minimal stub of the SAP NetWeaver RFC SDK public headers.
 *
 * PURPOSE
 *   This is NOT the SAP SDK and cannot link against libsapnwrfc.  It exists so
 *   that Cython can translate src/pyrfc/_cyrfc.pyx on machines that have no
 *   SDK installed, which lets CI verify (a) that PyRFC builds with a current
 *   Cython and (b) that every C symbol, struct field and enumerator PyRFC
 *   relies on still exists with the documented shape.
 *
 * PROVENANCE
 *   Generated by tools/pl20_symbol_audit.py from the public Doxygen bundle for
 *   SAP NW RFC SDK 7.50 PL20:
 *   sap_nwrfcsdk_750_20_documentation.zip -> html/sapnwrfc_8h_source.html
 *   Only declarations are reproduced; no implementation, no binaries.
 *
 * LICENCE NOTE
 *   The declarations below describe a public, documented ABI.  They are
 *   published for interoperability testing only and are not a substitute for
 *   the SDK licence.  Do not ship this file in a wheel.
 */
#ifndef PYRFC_STUB_SAPNWRFC_H
#define PYRFC_STUB_SAPNWRFC_H

#include "sapucrfc.h"

#ifdef __cplusplus
extern "C" {
#endif
"""

STUB_EPILOGUE = """\
#ifdef __cplusplus
}
#endif

#endif /* PYRFC_STUB_SAPNWRFC_H */
"""


def emit_stub(pyrfc: dict, pl20: dict, outdir: Path) -> None:
    """Emit stub headers covering exactly the symbols PyRFC binds."""
    outdir.mkdir(parents=True, exist_ok=True)
    lines = [STUB_PREAMBLE]

    # --- types PyRFC needs but that live in sapucrfc.h -------------------
    used_types = set()
    for decl in pyrfc["functions"].values():
        for p in [decl["ret"], *decl["params"]]:
            used_types.update(re.findall(r"[A-Za-z_]\w*", p))
    for fields in pyrfc["structs"].values():
        for f in fields:
            used_types.update(re.findall(r"[A-Za-z_]\w*", f["type"]))

    lines.append("/* ---- forward declarations ---- */")
    for name in sorted(pyrfc["structs"]):
        lines.append(f"typedef struct _{name} {name};")
    lines.append("")

    # --- enum bodies -----------------------------------------------------
    lines.append("/* ---- enums (as documented for PL20) ---- */")
    for name in sorted(pyrfc["enums"]):
        ref = pl20["enums"].get(name)
        if not ref:
            continue
        lines.append(f"enum _{name} {{")
        for e in ref:
            val = f" = {e['value']}" if e["value"] else ""
            lines.append(f"    {e['name']}{val},")
        lines.append("};")
        lines.append(f"typedef enum _{name} {name};")
        lines.append("")
    lines.append("")

    # Opaque handles are typedef'd in the SDK header rather than documented as
    # functions/structs, so reproduce the small set PyRFC declares. They must
    # precede structs, because RFC_FIELD_DESC contains RFC_TYPE_DESC_HANDLE.
    lines.append("/* ---- opaque handles ---- */")
    for name in (
        "DATA_CONTAINER_HANDLE",
        "RFC_STRUCTURE_HANDLE",
        "RFC_TABLE_HANDLE",
        "RFC_FUNCTION_DESC_HANDLE",
        "RFC_FUNCTION_HANDLE",
        "RFC_TYPE_DESC_HANDLE",
        "RFC_CONNECTION_HANDLE",
        "RFC_TRANSACTION_HANDLE",
        "RFC_UNIT_HANDLE",
        "RFC_METADATA_QUERY_RESULT_HANDLE",
        "RFC_THROUGHPUT_HANDLE",
        "RFC_SERVER_HANDLE",
    ):
        base = pyrfc["typedefs"].get(name)
        if base:
            lines.append(f"typedef {base} {name};")
    lines.append("")

    # --- struct bodies ---------------------------------------------------
    lines.append("/* ---- structs (as documented for PL20) ---- */")
    for name in sorted(pyrfc["structs"]):
        ref = pl20["structs"].get(name)
        if not ref:
            continue
        lines.append(f"struct _{name} {{")
        for f in ref:
            if not f.get("name"):
                continue
            lines.append(f"    {f['type']} {f['name']}{f['dims']};")
        lines.append("};")
        lines.append("")
    lines.append("")

    lines.append("/* ---- callback types ---- */")
    lines.extend(
        [
            "typedef RFC_RC (*RFC_SERVER_FUNCTION)(RFC_CONNECTION_HANDLE, RFC_FUNCTION_HANDLE, RFC_ERROR_INFO*);",
            "typedef RFC_RC (*RFC_FUNC_DESC_CALLBACK)(const SAP_UC*, RFC_ATTRIBUTES, RFC_FUNCTION_DESC_HANDLE*);",
            "typedef RFC_RC (*RFC_ON_AUTHORIZATION_CHECK)(RFC_CONNECTION_HANDLE, RFC_SECURITY_ATTRIBUTES*, RFC_ERROR_INFO*);",
            "typedef RFC_RC (*RFC_ON_CHECK_UNIT)(RFC_CONNECTION_HANDLE, const RFC_UNIT_IDENTIFIER*);",
            "typedef RFC_RC (*RFC_ON_COMMIT_UNIT)(RFC_CONNECTION_HANDLE, const RFC_UNIT_IDENTIFIER*);",
            "typedef RFC_RC (*RFC_ON_ROLLBACK_UNIT)(RFC_CONNECTION_HANDLE, const RFC_UNIT_IDENTIFIER*);",
            "typedef RFC_RC (*RFC_ON_CONFIRM_UNIT)(RFC_CONNECTION_HANDLE, const RFC_UNIT_IDENTIFIER*);",
            "typedef RFC_RC (*RFC_ON_GET_UNIT_STATE)(RFC_CONNECTION_HANDLE, const RFC_UNIT_IDENTIFIER*, RFC_UNIT_STATE*);",
            "typedef RFC_RC (*RFC_ON_CHECK_TRANSACTION)(RFC_CONNECTION_HANDLE, const SAP_UC*);",
            "typedef RFC_RC (*RFC_ON_COMMIT_TRANSACTION)(RFC_CONNECTION_HANDLE, const SAP_UC*);",
            "typedef RFC_RC (*RFC_ON_ROLLBACK_TRANSACTION)(RFC_CONNECTION_HANDLE, const SAP_UC*);",
            "typedef RFC_RC (*RFC_ON_CONFIRM_TRANSACTION)(RFC_CONNECTION_HANDLE, const SAP_UC*);",
        ]
    )
    lines.append("")

    # --- function prototypes ---------------------------------------------
    lines.append("/* ---- functions (as documented for PL20) ---- */")
    for name in sorted(pyrfc["functions"]):
        ref = pl20["functions"].get(name)
        if not ref:
            lines.append(f"/* !! {name}: NOT FOUND in PL20 */")
            continue
        params = ", ".join(ref["params"]) if ref["params"] else "void"
        lines.append(f"{ref['ret']} {name}({params});")
    lines.append("")

    (outdir / "sapnwrfc.h").write_text(
        "\n".join(lines) + "\n" + STUB_EPILOGUE, encoding="utf-8"
    )
    (outdir / "sapucrfc.h").write_text(STUB_SAPUCRFC, encoding="utf-8")


STUB_SAPUCRFC = """\
/*
 * Minimal stub of sapucrfc.h (the SAP Unicode typedef header).
 * See the provenance note in sapnwrfc.h.
 */
#ifndef PYRFC_STUB_SAPUCRFC_H
#define PYRFC_STUB_SAPUCRFC_H

#include <stddef.h>

typedef unsigned short SAP_UC;      /* UTF-16 code unit */
typedef unsigned short SAP_CHAR;
typedef unsigned short SAP_USHORT;
typedef unsigned short SAP_UTF16;
typedef unsigned long long SAP_ULLONG;
typedef unsigned char SAP_RAW;

typedef SAP_RAW RFC_BYTE;
typedef SAP_UC  RFC_CHAR;
typedef RFC_CHAR RFC_NUM;
typedef SAP_RAW  RFC_INT1;
typedef short    RFC_INT2;
typedef int      RFC_INT;
typedef long long RFC_INT8;
typedef double   RFC_FLOAT;
typedef RFC_CHAR RFC_DATE[8];
typedef RFC_CHAR RFC_TIME[6];
typedef RFC_CHAR RFC_ABAP_NAME[30 + 1];
typedef RFC_CHAR RFC_PARAMETER_DEFVALUE[30 + 1];
typedef RFC_CHAR RFC_PARAMETER_TEXT[79 + 1];

#define RFC_TID_LN 24
typedef SAP_UC RFC_TID[RFC_TID_LN + 1];
#define RFC_UNITID_LN 32
typedef SAP_UC RFC_UNITID[RFC_UNITID_LN + 1];

/* Unicode helpers exported by the SDK's sapucum library. */
size_t strlenU(const SAP_UC *s);
SAP_UC *mallocU(size_t n);
void strncpyU(SAP_UC *dst, const SAP_UC *src, size_t n);
void memsetR(void *p, unsigned short c, size_t n);

#endif /* PYRFC_STUB_SAPUCRFC_H */
"""


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------
def render_md(report: dict, pl20_version: str) -> str:
    out = []
    fn = report["functions"]
    same = [f for f in fn if f["status"] == "same"]
    changed = [f for f in fn if f["status"] != "same"]
    out.append(f"# PL20 API compatibility audit ({pl20_version})\n")
    out.append(
        f"PyRFC binds **{len(fn)}** SDK functions: **{len(same)}** identical, "
        f"**{len(changed)}** qualifier-only/alias-only differences, "
        f"**{sum(f['status'] in {'MISSING', 'CHANGED'} for f in fn)}** "
        "ABI-breaking differences.\n"
    )
    out.append("## Functions\n")
    out.append("| Symbol | Status | PyRFC declaration | PL20 declaration |")
    out.append("| --- | --- | --- | --- |")
    for f in fn:
        p = f["pyrfc"]
        ref = f["pl20"]
        pd = f"`{p['ret']} {f['symbol']}({', '.join(p['params'])})`"
        if ref:
            rd = f"`{ref['ret']} {f['symbol']}({', '.join(ref['params'])})`"
        else:
            rd = "**not documented**"
        mark = "" if f["status"] == "same" else "**"
        out.append(f"| {mark}{f['symbol']}{mark} | {f['status']} | {pd} | {rd} |")

    out.append("\n## Structs\n")
    out.append("| Struct | Status | Added in PL20 | Removed | Type/len changes |")
    out.append("| --- | --- | --- | --- | --- |")
    for s in report["structs"]:
        added = ", ".join(a["name"] for a in s.get("added", [])) or "-"
        removed = ", ".join(s.get("removed", [])) or "-"
        chg = ", ".join(c["name"] for c in s.get("changed", [])) or "-"
        out.append(f"| {s['symbol']} | {s['status']} | {added} | {removed} | {chg} |")

    out.append("\n## Enums\n")
    out.append("| Enum | Status | Added in PL20 | Removed |")
    out.append("| --- | --- | --- | --- |")
    for e in report["enums"]:
        added = ", ".join(e.get("added", [])) or "-"
        removed = ", ".join(e.get("removed", [])) or "-"
        out.append(f"| {e['symbol']} | {e['status']} | {added} | {removed} |")

    out.append(
        f"\n## PL20 symbols PyRFC does not bind ({len(report['unused_pl20_functions'])})\n"
    )
    out.append("Not a problem - informational only.\n")
    out.append(", ".join(f"`{n}`" for n in report["unused_pl20_functions"]))
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--doc-html", required=True, type=Path, help="extracted Doxygen html/ dir"
    )
    ap.add_argument("--format", default="md", choices=["md", "json"])
    ap.add_argument("--emit-stub", type=Path, help="write stub headers here")
    ap.add_argument("--version-label", default="SAP NW RFC SDK 7.50 PL20")
    args = ap.parse_args(argv)

    header_html = args.doc_html / "sapnwrfc_8h_source.html"
    if not header_html.exists():
        print(f"missing {header_html}", file=sys.stderr)
        return 2

    pl20 = parse_header(doxygen_source_to_text(header_html))
    pyrfc = parse_pxd(PXD.read_text(encoding="utf-8"))
    report = diff(pyrfc, pl20)

    if args.emit_stub:
        emit_stub(pyrfc, pl20, args.emit_stub)
        print(f"stub headers written to {args.emit_stub}", file=sys.stderr)

    if args.format == "json":
        print(json.dumps(report, indent=2))
    else:
        print(render_md(report, args.version_label))

    broken = (
        [f for f in report["functions"] if f["status"] in {"MISSING", "CHANGED"}]
        + [
            s
            for s in report["structs"]
            if s.get("added")
            or s.get("removed")
            or s.get("changed")
            or not s["order_same"]
        ]
        + [e for e in report["enums"] if e.get("removed") or not e["order_same"]]
    )
    return 0 if not broken else 1


if __name__ == "__main__":
    raise SystemExit(main())
