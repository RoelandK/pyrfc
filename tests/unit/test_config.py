# SPDX-License-Identifier: Apache-2.0

import pytest

from pyrfc import RFCError
from pyrfc._config import (
    CLIENT_CONFIG_DEFAULTS,
    SERVER_CONFIG_DEFAULTS,
    normalize_client_config,
    normalize_server_config,
)


def test_client_defaults_are_stable_and_complete():
    assert normalize_client_config(None) == {
        "rstrip": True,
        "return_import_params": False,
        "dtime": False,
        "check_date": True,
        "check_time": True,
        "timeout": None,
        "table_bulk": True,
    }


def test_client_custom_values_are_not_coerced():
    config = {
        "rstrip": False,
        "return_import_params": True,
        "dtime": True,
        "check_date": False,
        "check_time": False,
        "timeout": 0,
        "table_bulk": False,
    }
    normalized = normalize_client_config(config)
    assert normalized == config
    assert normalized is not config


def test_unknown_client_option_preserves_public_error():
    with pytest.raises(RFCError) as excinfo:
        normalize_client_config({"xtimeout": 123})
    assert str(excinfo.value) == (
        "Connection configuration option 'xtimeout' is not supported"
    )


def test_each_call_returns_a_fresh_options_dict():
    first = normalize_client_config(None)
    first["rstrip"] = False
    assert normalize_client_config(None)["rstrip"] is True
    assert CLIENT_CONFIG_DEFAULTS["rstrip"] is True


def test_server_defaults_include_callbacks_and_port():
    config = normalize_server_config(None)
    assert config["debug"] is False
    assert config["server_log"] is False
    assert config["authorization_check"] is None
    assert config["authentication_check"] is None
    assert config["port"] == 8080
    assert config["check_date"] is True
    assert config["check_time"] is True
    assert config["table_bulk"] is True
    assert SERVER_CONFIG_DEFAULTS["port"] == 8080


def test_server_rejects_client_only_options():
    with pytest.raises(RFCError, match="'timeout' is not supported"):
        normalize_server_config({"timeout": 10})
