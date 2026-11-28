# SPDX-License-Identifier: Apache-2.0

"""Read a large ABAP table in pages and compare PL20 bulk decoding paths."""

import os
from time import perf_counter

from pyrfc import Connection


def read_page(conn: Connection, table: str, skip: int, rows: int, *, bulk: bool):
    return conn.call(
        "RFC_READ_TABLE",
        options={"table_bulk": bulk, "timeout": 120},
        QUERY_TABLE=table,
        ROWCOUNT=rows,
        SKIP=skip,
    )["DATA"]


def main() -> None:
    table = os.environ.get("SAP_TABLE", "DD04T")
    page_size = int(os.environ.get("SAP_PAGE_SIZE", "5000"))
    pages = int(os.environ.get("SAP_PAGES", "3"))

    with Connection(
        ashost=os.environ["SAP_ASHOST"],
        sysnr=os.environ["SAP_SYSNR"],
        client=os.environ["SAP_CLIENT"],
        user=os.environ["SAP_USER"],
        passwd=os.environ["SAP_PASSWD"],
        lang=os.environ.get("SAP_LANG", "EN"),
        config={"table_bulk": True},
    ) as conn:
        for bulk in (True, False):
            started = perf_counter()
            total = 0
            for page in range(pages):
                total += len(
                    read_page(conn, table, page * page_size, page_size, bulk=bulk)
                )
            elapsed = perf_counter() - started
            print(f"bulk={bulk}: rows={total}, seconds={elapsed:.3f}")


if __name__ == "__main__":
    main()
