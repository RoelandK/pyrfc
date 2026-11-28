# SPDX-License-Identifier: Apache-2.0

import pytest

from pyrfc import Connection, Throughput, configure_transport

from tests.config import CONNECTION_PARAMS


def _rows(count):
    return [
        {
            "RFCFLOAT": 1.25,
            "RFCCHAR1": "A",
            "RFCCHAR2": "BC",
            "RFCCHAR4": f"{index:04d}",
            "RFCINT1": index % 255,
            "RFCINT2": index,
            "RFCINT4": index,
            "RFCHEX3": b"\x01\x02\x03",
            "RFCTIME": "121120",
            "RFCDATE": "20240101",
            "RFCDATA1": "1DATA1",
            "RFCDATA2": "DATA222",
        }
        for index in range(count)
    ]


@pytest.mark.parametrize("bulk", [True, False])
def test_bulk_and_legacy_table_paths_return_the_same_rows(bulk):
    rows = _rows(100)
    with Connection(**CONNECTION_PARAMS) as conn:
        result = conn.call(
            "STFC_STRUCTURE",
            options={"table_bulk": bulk},
            IMPORTSTRUCT=rows[0],
            RFCTABLE=rows,
        )
    assert result["RFCTABLE"][: len(rows)] == rows
    assert len(result["RFCTABLE"]) == len(rows) + 1


def test_extended_throughput_counters_are_additive():
    with Connection(**CONNECTION_PARAMS) as conn, Throughput([conn]) as monitor:
        conn.call("STFC_CONNECTION", REQUTEXT="PL20 diagnostics")
        base = monitor.stats
        extended = monitor.stats_extended
    assert set(base) == {
        "numberOfCalls",
        "sentBytes",
        "receivedBytes",
        "applicationTime",
        "totalTime",
        "serializationTime",
        "deserializationTime",
    }
    assert set(extended) == base | {
        "serverTime",
        "networkReadingTime",
        "networkWritingTime",
    }


def test_transport_configuration_wrapper_accepts_pl20_settings():
    configure_transport(socket_trace_level=0, global_logon_timeout=60)
