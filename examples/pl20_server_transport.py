# SPDX-License-Identifier: Apache-2.0

"""PL20 server-context and transport-configuration examples."""

from pyrfc import Connection, Server, configure_transport


def configure_websocket_defaults() -> None:
    """Process-wide PL20 transport settings; call before opening connections."""
    configure_transport(
        websocket_ping_interval=30,
        websocket_pong_timeout=30,
        global_logon_timeout=60,
        message_server_response_timeout=30,
        cpic_keepalive=30,
        cpic_pong_timeout=10,
        socket_trace_level=0,
    )


def bgRFC_handler(request_context=None, **params):
    """Inspect PL20 bgRFC queue/session metadata in a Python RFC server."""
    context = request_context["server_context"]
    print("call type:", context["call_type"])
    print("session id:", context["session_id"])
    print("unit:", context.get("unit_identifier"))
    print("queue names:", context.get("queue_names", []))
    return {}


def start_server(server_params: dict, client_params: dict) -> Server:
    server = Server(
        server_params,
        client_params,
        config={"table_bulk": True, "check_time": False},
    )
    server.add_function("Z_BGRFC_HANDLER", bgRFC_handler)
    server.start()
    return server


def open_wsrfc_connection() -> Connection:
    """X.509 wsRFC example; certificate and key must be DER files."""
    return Connection(
        wshost="sap.example.com",
        wsport=443,
        ws_path="/sap/bc/icm_path",
        tls_client_cert="/path/client.der",
        tls_client_key="/path/client-key.der",
        config={"table_bulk": True},
    )
