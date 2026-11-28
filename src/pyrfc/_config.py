# SPDX-FileCopyrightText: 2013 SAP SE Srdjan Boskovic <srdjan.boskovic@sap.com>
#
# SPDX-License-Identifier: Apache-2.0

"""Pure-Python configuration validation shared by the Cython binding and tests."""

from collections.abc import Mapping

from pyrfc._exception import RFCError

CLIENT_CONFIG_DEFAULTS = {
    "rstrip": True,
    "return_import_params": False,
    "dtime": False,
    "check_date": True,
    "check_time": True,
    "timeout": None,
    "table_bulk": True,
}

SERVER_CONFIG_DEFAULTS = {
    "rstrip": True,
    "dtime": False,
    "check_date": True,
    "check_time": True,
    "debug": False,
    "server_log": False,
    "authorization_check": None,
    "authentication_check": None,
    "port": 8080,
    "table_bulk": True,
}


def normalize_config(config: Mapping | None, defaults: Mapping) -> dict:
    """Validate option names and return a fresh dict with defaults applied.

    The historical error type and message are part of PyRFC's public behaviour,
    so they are deliberately preserved here rather than delegated to a schema
    library. Values are not coerced: the Cython layer has always accepted the
    values supplied by the caller.
    """
    config = config or {}
    for key in config:
        if key not in defaults:
            raise RFCError(f"Connection configuration option '{key}' is not supported")
    return {key: config.get(key, default) for key, default in defaults.items()}


def normalize_client_config(config: Mapping | None) -> dict:
    """Return validated client-connection options."""
    return normalize_config(config, CLIENT_CONFIG_DEFAULTS)


def normalize_server_config(config: Mapping | None) -> dict:
    """Return validated RFC-server options."""
    return normalize_config(config, SERVER_CONFIG_DEFAULTS)
