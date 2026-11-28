# PyRFC modernization report

## Scope and baseline

This directory is a modernization fork of `SAP-archive/PyRFC`, based on upstream
commit `5d4a20a` (`Clarification regarding NW RFC SDK patch levels`). Upstream is
archived, its PyPI releases are yanked, and its last tagged release is 3.3.1. The
archived `main` branch already contained unreleased 3.4 work, including server
authorization handlers and WebSocket-related declarations.

The baseline had three practical problems:

1. `setup.py` exited whenever `SAPNWRFC_HOME` was unset, so even metadata and
   sdist operations required the proprietary SDK.
2. Packaging and Python declarations were stale (`>=3.8`, no 3.13/3.14,
   legacy Windows `PYTHONSOURCE`/PCbuild assumptions).
3. The test suite consisted almost entirely of live ABAP tests and could not be
   collected on a machine without the SDK.

No SAP NW RFC SDK binaries, SAP S-user account, or ABAP system were available in
this environment. Nothing below claims a live RFC round-trip.

## What changed

### Packaging and build

- PEP 621 metadata and PEP 639 license expression; Python 3.10–3.14 declared.
- Cython `>=3.1,<4`; translation uses setuptools' normal `build_ext` rather than
  `Cython.Distutils`.
- SDK validation moved into `build_ext`. Metadata and sdist builds now work
  without SAP libraries; wheel builds fail early with an actionable
  `SAPNWRFC_HOME` error.
- Removed the obsolete Windows `PYTHONSOURCE` and `PCbuild` assumptions. Modern
  MSVC supplies Python headers/libraries itself.
- Added `py.typed`, public API stubs, optional test/lint/docs dependencies,
  updated tox environments, and GitHub Actions workflows.

### SAP NW RFC SDK 7.50 PL20 compatibility

The public PL20 Doxygen header was audited against every function, struct and
enum PyRFC declares. See [`PL20_AUDIT.md`](PL20_AUDIT.md).

Findings and fixes:

- All **112** SDK functions PyRFC calls still exist. **61** declarations are
  identical and **51** differ only by `const` qualifiers or equivalent opaque
  handle aliases. There are **zero ABI-breaking function differences**.
- `RFC_SERVER_CONTEXT` gained `queueNamesCount` and `queueNames` after PyRFC's
  declaration. Because the SDK fills this struct through an output pointer,
  the old Cython declaration allocated too little storage. Both fields are now
  declared.
- Server callback typedefs now use the PL20 `const` parameter types.
- `RfcCreateServer` now returns `RFC_SERVER_HANDLE`, matching PL20. Both handle
  aliases are `void *`, so this is source-level cleanup rather than an ABI
  break.
- Added PL20 `RFC_ERROR_GROUP` members and `RFCTYPE_BOX` /
  `RFCTYPE_GENERIC_BOX`. New error groups map to `ExternalRuntimeError`; an
  unknown group now falls back to `RFCLibError` instead of raising `KeyError`.
- Reordered `RFC_PARAMETER_DESC` to match the public header. Cython uses the C
  header's layout, but matching the declaration avoids future confusion.

The generated Cython C++ was compiled in syntax-only mode against the generated
PL20 stub headers with GCC. This verifies that the declarations, callback
qualifiers, opaque handles and struct fields form a compilable whole without
requiring SAP's binaries. It does **not** verify linking or runtime behaviour.

### Pure-Python helpers and small fixes

- Connection/server option validation moved to `pyrfc._config`, preserving the
  historical defaults and exact unknown-option error.
- ABAP DATE/TIME conversion moved to `pyrfc._convert`, preserving initial-value,
  `dtime`, `check_date` and `check_time` semantics. This makes the conversion
  behaviour testable without the SDK.
- Replaced deprecated `datetime.utcnow()` with a timezone-aware UTC call.
- Fixed trailing commas in `wrapSecurityAttributes` that assigned one-element
  tuples to `sncName` and `ssoTicket`.
- Removed unused imports and existing Cython lint violations.
- Importing `pyrfc` without the extension no longer prints a DLL error. The
  exception/configuration/conversion modules remain importable, and the import
  failure is available as `pyrfc._extension_error`.

### Tests and CI

- Legacy live tests moved to `tests/integration/` and are opt-in via
  `PYRFC_RUN_INTEGRATION=1`; they skip cleanly without the extension.
- New `tests/unit/` suite covers option validation, DATE/TIME conversion,
  exception hierarchy, utility helpers, package import behaviour, Cython
  translation and the PL20 struct/handle declarations.
- `quality.yml` runs lint, unit tests, sdist creation, Cython translation plus
  stub-header compilation, and the public PL20 API audit.
- `sdk-build.yml` is a manual workflow for a runner that already has the SDK. It
  builds/imports a wheel and can optionally run live integration tests.

## Verification performed here

Environment: Windows, CPython 3.13.3, Cython 3.3.2, setuptools 84.2.1.

| Check                                          | Result                                                 |
| ---------------------------------------------- | ------------------------------------------------------ |
| `pytest tests/unit`                            | **45 passed**                                          |
| Pure-Python coverage                           | **96%** (extension code not instrumented)              |
| `ruff check` / `ruff format --check`           | passed                                                 |
| `cython-lint --max-line-length=180`            | passed                                                 |
| Cython `.pyx` → C++ translation                | passed                                                 |
| GCC C++ syntax-only compile against PL20 stubs | passed                                                 |
| PL20 public-API audit                          | passed; 0 ABI-breaking differences                     |
| `python -m build --sdist`                      | passed                                                 |
| `python -m build --wheel` without SDK          | failed as intended with explicit `SAPNWRFC_HOME` error |

Reproduce the no-SDK checks from the repository root:

```powershell
uv venv --python 3.13 .venv
uv pip install --python .venv\Scripts\python.exe "pytest>=8" "pytest-cov>=5" "Cython>=3.1,<4" "setuptools>=77" "ruff>=0.11" "cython-lint>=0.16" "build>=1.2"
$env:PYTHONPATH = "src"
.venv\Scripts\python.exe -m pytest tests/unit
.venv\Scripts\ruff.exe check src tests/unit tools setup.py
.venv\Scripts\cython-lint.exe src/pyrfc --max-line-length=180
.venv\Scripts\python.exe -m build --sdist
```

Installing `.[test,lint]` directly would attempt to build the extension; use the
explicit tool installation shown above, or `pip install` the listed dependencies
without installing the project. Tox's `unit`, `linter` and `sdist` environments
already do this correctly.

## Blocked / not verified

- No SDK binaries: no real link, wheel build, import of `_cyrfc`, or native call.
- No ABAP system: no client/server round-trip, SNC, tRFC/qRFC/bgRFC, basXML,
  WebSocket, throughput, timeout or error-classification test.
- Only Windows/Python 3.13 was executed locally. Linux, macOS and Python
  3.10–3.14 are configured for CI but not run here.
- The PL20 stub header is generated from public documentation. It is sufficient
  for syntax checking, but it is not a substitute for SAP's real header macros,
  calling conventions or runtime libraries.

## Remaining risks and shipping path

1. **The SDK remains proprietary.** A maintainer still needs an S-user and may
   not redistribute SAP's libraries. This fork solves tooling, not licensing.
2. **The `pyrfc` PyPI name is yanked/taken.** A real release needs a new package
   name or an explicit transfer from SAP.
3. **Live behaviour is unverified here.** Before release, run `sdk-build.yml` on
   a self-hosted SDK runner, then run the integration suite against a disposable
   ABAP system.
4. **Upstream is archived.** This needs a new maintained home and ownership, not
   just a pull request.
