# SPDX-License-Identifier: Apache-2.0

"""PL20 bulk-table examples.

The calls below are deliberately ordinary PyRFC calls. On this feature branch,
``table_bulk=True`` selects the PL20 bulk APIs internally:

* input tables: ``RfcReserveCapacity`` + ``RfcAppendNewRows`` +
  ``RfcGetStructureByIndex``;
* output tables: ``RfcGetStructureByIndex`` instead of move/delete iteration.

Set ``SAP_ASHOST``, ``SAP_SYSNR``, ``SAP_CLIENT``, ``SAP_USER`` and
``SAP_PASSWD`` to run against a real system. No connection is attempted when the
module is imported.
"""

import os

from pyrfc import Connection, Throughput


def connection() -> Connection:
    return Connection(
        ashost=os.environ["SAP_ASHOST"],
        sysnr=os.environ["SAP_SYSNR"],
        client=os.environ["SAP_CLIENT"],
        user=os.environ["SAP_USER"],
        passwd=os.environ["SAP_PASSWD"],
        lang=os.environ.get("SAP_LANG", "EN"),
        config={"table_bulk": True},
    )


def send_rows(conn: Connection, rows: list[dict], module: str = "Z_BULK_ECHO") -> dict:
    """Send a large table parameter to an RFC-enabled function module.

    Replace ``Z_BULK_ECHO`` with your own module. ``IT_ROWS`` must be declared as
    a TABLES/CHANGING table parameter with a structure line type.
    """
    return conn.call(module, options={"table_bulk": True}, IT_ROWS=rows)


def read_rows(conn: Connection, table_name: str, max_rows: int = 10_000) -> list[dict]:
    """Read a table through RFC_READ_TABLE using the bulk decode path."""
    result = conn.call(
        "RFC_READ_TABLE",
        options={"table_bulk": True, "timeout": 120},
        QUERY_TABLE=table_name,
        ROWCOUNT=max_rows,
    )
    return result["DATA"]


def legacy_send_rows(conn: Connection, rows: list[dict], module: str) -> dict:
    """Opt out for comparison or troubleshooting."""
    return conn.call(module, options={"table_bulk": False}, IT_ROWS=rows)


def main() -> None:
    with connection() as conn, Throughput([conn]) as monitor:
        rows = [{"RFCFLOAT": 1.25, "RFCCHAR4": f"{i:04d}"} for i in range(10_000)]
        sent = send_rows(conn, rows)
        print("sent rows:", len(sent.get("ET_ROWS", rows)))

        data = read_rows(conn, "DD04T", max_rows=1_000)
        print("read rows:", len(data))
        print("base stats:", monitor.stats)
        print("PL20 stats:", monitor.stats_extended)


if __name__ == "__main__":
    main()
