# SPDX-License-Identifier: Apache-2.0

"""Python RFC server receiving a bulk table and PL20 request context."""

import os

from pyrfc import Server


def bulk_echo(request_context=None, IT_ROWS=None):
    rows = IT_ROWS or []
    context = request_context["server_context"] if request_context else {}
    print("call type:", context.get("call_type"))
    print("session id:", context.get("session_id"))
    print("queue names:", context.get("queue_names", []))
    return {"ET_ROWS": rows, "EV_COUNT": len(rows)}


def main() -> None:
    server = Server(
        {
            "gwhost": os.environ["SAP_GWHOST"],
            "gwserv": os.environ.get("SAP_GWSERV", "3300"),
            "program_id": os.environ["SAP_PROGRAM_ID"],
        },
        {
            "ashost": os.environ["SAP_ASHOST"],
            "sysnr": os.environ["SAP_SYSNR"],
            "client": os.environ["SAP_CLIENT"],
            "user": os.environ["SAP_USER"],
            "passwd": os.environ["SAP_PASSWD"],
            "lang": os.environ.get("SAP_LANG", "EN"),
        },
        config={"table_bulk": True, "check_time": False, "server_log": True},
    )
    server.add_function("Z_PL20_BULK_ECHO", bulk_echo)
    server.start()
    print("RFC server started; press Ctrl-C to stop.")
    try:
        while True:
            input("Press Enter to stop...")
            break
    except KeyboardInterrupt:
        pass
    finally:
        server.stop()


if __name__ == "__main__":
    main()
