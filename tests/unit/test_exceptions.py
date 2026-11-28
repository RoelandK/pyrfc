# SPDX-License-Identifier: Apache-2.0

import pytest

from pyrfc import (
    ABAPApplicationError,
    ABAPRuntimeError,
    CommunicationError,
    ExternalApplicationError,
    ExternalAuthorizationError,
    ExternalRuntimeError,
    LogonError,
    RFCError,
    RFCLibError,
)


@pytest.mark.parametrize(
    "error_type",
    [
        ABAPApplicationError,
        ABAPRuntimeError,
        CommunicationError,
        ExternalApplicationError,
        ExternalAuthorizationError,
        ExternalRuntimeError,
        LogonError,
    ],
)
def test_all_rfc_errors_share_the_public_hierarchy(error_type):
    error = error_type("failure")
    assert isinstance(error, RFCLibError)
    assert isinstance(error, RFCError)
    assert isinstance(error, Exception)


def test_error_fields_are_preserved():
    error = CommunicationError(
        "link down",
        code=1,
        key="RFC_COMMUNICATION_FAILURE",
        msg_class="SY",
        msg_type="E",
        msg_number="123",
        msg_v1="one",
        msg_v2="two",
        msg_v3="three",
        msg_v4="four",
    )
    assert error.message == "link down"
    assert error.code == 1
    assert error.key == "RFC_COMMUNICATION_FAILURE"
    assert error.msg_class == "SY"
    assert error.msg_type == "E"
    assert error.msg_number == "123"
    assert (error.msg_v1, error.msg_v2, error.msg_v3, error.msg_v4) == (
        "one",
        "two",
        "three",
        "four",
    )
    assert "link down" in str(error)


def test_logon_error_keeps_its_default_code_and_key():
    error = LogonError("bad credentials")
    assert error.code == 2
    assert error.key == "RFC_LOGON_FAILURE"
