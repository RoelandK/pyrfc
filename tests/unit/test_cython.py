# SPDX-License-Identifier: Apache-2.0

from pathlib import Path

from Cython.Build import cythonize
from setuptools import Extension

ROOT = Path(__file__).resolve().parents[2]


def test_cython_source_translates_without_the_sdk(tmp_path):
    extension = Extension(
        "pyrfc._cyrfc",
        sources=[str(ROOT / "src" / "pyrfc" / "_cyrfc.pyx")],
        language="c++",
    )
    extensions = cythonize(
        [extension],
        build_dir=str(tmp_path / "cython"),
        compiler_directives={"language_level": "3", "embedsignature": True},
        annotate=False,
        force=True,
        quiet=True,
    )
    generated = Path(extensions[0].sources[0])
    assert generated.is_file()
    assert generated.stat().st_size > 100_000


def test_pl20_struct_and_handle_declarations_are_present():
    pxd = (ROOT / "src" / "pyrfc" / "csapnwrfc.pxd").read_text(encoding="utf-8")
    assert "unsigned queueNamesCount" in pxd
    assert "SAP_UC **queueNames" in pxd
    assert "RFC_SERVER_HANDLE RfcCreateServer" in pxd
    assert "EXTERNAL_AUTHENTICATION_FAILURE" in pxd
    assert "CRYPTOLIB_FAILURE" in pxd
    assert "LOCKING_FAILURE" in pxd


def test_pl20_bulk_diagnostics_and_transport_declarations_are_present():
    pxd = (ROOT / "src" / "pyrfc" / "csapnwrfc.pxd").read_text(encoding="utf-8")
    pyx = (ROOT / "src" / "pyrfc" / "_cyrfc.pyx").read_text(encoding="utf-8")
    for symbol in (
        "RfcAppendNewRows",
        "RfcReserveCapacity",
        "RfcGetStructureByIndex",
        "RfcCloneTable",
        "RfcGetServerTime",
        "RfcGetNetworkReadingTime",
        "RfcGetNetworkWritingTime",
        "RfcSetWebsocketPingInterval",
        "RfcSetClientCipherSuites",
    ):
        assert symbol in pxd
    assert "_MASK_TABLE_BULK" in pyx
    assert "stats_extended" in pyx
    assert "queue_names" in pyx
    assert "configure_transport" in pyx
