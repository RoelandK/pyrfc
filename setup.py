# SPDX-FileCopyrightText: 2013 SAP SE Srdjan Boskovic <srdjan.boskovic@sap.com>
#
# SPDX-License-Identifier: Apache-2.0

"""Setuptools extension configuration for the SAP NW RFC SDK binding.

Metadata/sdist operations deliberately work without the proprietary SDK. Only
``build_ext`` requires ``SAPNWRFC_HOME`` and fails with an actionable message.
"""

import os
import sys
from pathlib import Path

from setuptools import Extension, setup
from setuptools.command.build_ext import build_ext

ROOT = Path(__file__).resolve().parent
PACKAGE_NAME = "pyrfc"
MODULE_NAME = "_cyrfc"
PYX = ROOT / "src" / PACKAGE_NAME / f"{MODULE_NAME}.pyx"
CPP = PYX.with_suffix(".cpp")

build_cython = os.environ.get("PYRFC_BUILD_CYTHON", "yes").lower() not in {
    "0",
    "false",
    "no",
}
if build_cython:
    try:
        from Cython.Build import cythonize
    except ImportError as exc:  # pragma: no cover - isolated build env supplies it
        raise SystemExit(
            "Cython >= 3.1 is required to build PyRFC from source. "
            "Install the build requirements or set PYRFC_BUILD_CYTHON=no "
            "to use a pre-generated .cpp file."
        ) from exc
elif not CPP.exists():  # pragma: no cover - configuration error
    raise SystemExit(
        f"PYRFC_BUILD_CYTHON=no was requested, but {CPP.relative_to(ROOT)} "
        "does not exist."
    )


class BuildExt(build_ext):
    """Fail early, before invoking a compiler, when the SDK is unavailable."""

    def build_extensions(self):
        sdk_home = os.environ.get("SAPNWRFC_HOME")
        if not sdk_home:
            raise RuntimeError(
                "Environment variable SAPNWRFC_HOME is not set. Set it to the "
                "root directory of SAP NetWeaver RFC SDK 7.50 (current patch "
                "level: PL20). The SDK requires an SAP S-user download and "
                "cannot be redistributed with PyRFC."
            )
        header = Path(sdk_home) / "include" / "sapnwrfc.h"
        if not header.is_file():
            raise RuntimeError(
                f"SAP NW RFC SDK header not found: {header}. "
                "Check SAPNWRFC_HOME; it must point to the directory containing "
                "include/sapnwrfc.h and lib/."
            )
        super().build_extensions()


sdk_home = os.environ.get("SAPNWRFC_HOME")
include_dirs = [str(Path(sdk_home) / "include")] if sdk_home else []
library_dirs = [str(Path(sdk_home) / "lib")] if sdk_home else []

if sys.platform.startswith("linux"):
    libraries = ["sapnwrfc", "sapucum"]
    macros = [
        ("NDEBUG", None),
        ("_LARGEFILE_SOURCE", None),
        ("_CONSOLE", None),
        ("_FILE_OFFSET_BITS", 64),
        ("SAPonUNIX", None),
        ("SAPwithUNICODE", None),
        ("SAPwithTHREADS", None),
        ("SAPonLIN", None),
    ]
    compile_args = [
        "-Wall",
        "-O2",
        "-fexceptions",
        "-funsigned-char",
        "-fno-strict-aliasing",
        "-Wno-deprecated-declarations",
        "-Wno-unused-function",
        "-fPIC",
        "-pthread",
    ]
    link_args = []
    runtime_library_dirs = library_dirs
elif sys.platform == "win32":
    libraries = ["sapnwrfc", "libsapucum"]
    macros = [
        ("SAPonNT", None),
        ("_CRT_NON_CONFORMING_SWPRINTFS", None),
        ("_CRT_SECURE_NO_DEPRECATES", None),
        ("_CRT_NONSTDC_NO_DEPRECATE", None),
        ("WIN32", None),
        ("_WIN32_WINNT", "0x0601"),
        ("WIN64", None),
        ("_AMD64_", None),
        ("NDEBUG", None),
        ("SAPwithUNICODE", None),
        ("UNICODE", None),
        ("_UNICODE", None),
        ("SAPwithTHREADS", None),
        ("_LARGEFILE_SOURCE", None),
        ("_CONSOLE", None),
        ("SAP_PLATFORM_MAKENAME", "ntintel"),
    ]
    compile_args = ["/EHs", "/MD", "/nologo", "/O2", "/W3"]
    link_args = ["/NXCOMPAT", "/MACHINE:amd64", "/nologo"]
    runtime_library_dirs = []
elif sys.platform == "darwin":
    macros = [
        ("NDEBUG", None),
        ("_LARGEFILE_SOURCE", None),
        ("_CONSOLE", None),
        ("_FILE_OFFSET_BITS", 64),
        ("SAPonUNIX", None),
        ("SAPwithUNICODE", None),
        ("SAPwithTHREADS", None),
        ("SAPonDARW", None),
    ]
    compile_args = [
        "-Wall",
        "-O2",
        "-fexceptions",
        "-funsigned-char",
        "-fno-strict-aliasing",
        "-Wno-deprecated-declarations",
        "-Wno-unused-function",
        "-fPIC",
        "-pthread",
        "-std=c++11",
        "-mmacosx-version-min=11.0",
    ]
    link_args = ["-stdlib=libc++", "-mmacosx-version-min=11.0"]
    runtime_library_dirs = library_dirs
else:  # pragma: no cover - setup metadata still works on unsupported platforms
    libraries = []
    macros = []
    compile_args = []
    link_args = []
    runtime_library_dirs = []

source = PYX if build_cython else CPP
extension = Extension(
    language="c++",
    name=f"{PACKAGE_NAME}.{MODULE_NAME}",
    sources=[str(source)],
    define_macros=macros,
    extra_compile_args=compile_args,
    extra_link_args=link_args,
    include_dirs=include_dirs,
    library_dirs=library_dirs,
    runtime_library_dirs=runtime_library_dirs,
    libraries=libraries,
)

ext_modules = [extension]
if build_cython:
    ext_modules = cythonize(
        ext_modules,
        build_dir=str(ROOT / "build" / "cython"),
        compiler_directives={
            "language_level": "3",
            "embedsignature": True,
        },
        annotate=False,
        quiet=True,
    )

setup(cmdclass={"build_ext": BuildExt}, ext_modules=ext_modules)
