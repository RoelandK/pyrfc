# SPDX-License-Identifier: Apache-2.0

"""Submit classic tRFC/qRFC and PL20 bgRFC units from Python."""

import os

from pyrfc import Connection


def connection() -> Connection:
    return Connection(
        ashost=os.environ["SAP_ASHOST"],
        sysnr=os.environ["SAP_SYSNR"],
        client=os.environ["SAP_CLIENT"],
        user=os.environ["SAP_USER"],
        passwd=os.environ["SAP_PASSWD"],
        lang=os.environ.get("SAP_LANG", "EN"),
    )


def submit_classic(conn: Connection, queue_name: str | None = None) -> None:
    unit = conn.initialize_unit(background=False)
    conn.fill_and_submit_unit(
        unit,
        [("STFC_CONNECTION", {"REQUTEXT": "classic tRFC/qRFC"})],
        queue_names=[queue_name] if queue_name else None,
    )
    conn.confirm_unit(unit)


def submit_background(conn: Connection, queue_name: str) -> None:
    unit = conn.initialize_unit(background=True)
    conn.fill_and_submit_unit(
        unit,
        [("STFC_CONNECTION", {"REQUTEXT": "PL20 bgRFC"})],
        queue_names=[queue_name],
        attributes={"client": "001", "t_code": "PL20"},
    )
    print("unit:", unit)
    print("state:", conn.get_unit_state(unit))
    conn.confirm_unit(unit)


def main() -> None:
    with connection() as conn:
        submit_classic(conn, os.environ.get("SAP_QUEUE"))
        submit_background(conn, os.environ["SAP_BGRFC_QUEUE"])


if __name__ == "__main__":
    main()
