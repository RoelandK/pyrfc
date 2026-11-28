# SPDX-License-Identifier: Apache-2.0

from datetime import date, datetime, time

import pytest

from pyrfc._convert import (
    format_abap_date,
    format_abap_time,
    parse_abap_date,
    parse_abap_time,
)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (date(2024, 2, 29), "20240229"),
        ("20240229", "20240229"),
    ],
)
def test_format_date(value, expected):
    assert format_abap_date(value) == expected


@pytest.mark.parametrize(
    "value", ["20241301", "20240230", "2024022", "abcdefgh", "00000000", 123]
)
def test_format_date_rejects_invalid_values(value):
    with pytest.raises(TypeError, match="date value required"):
        format_abap_date(value)


def test_format_date_check_can_be_disabled_for_server_compatibility():
    assert format_abap_date("20241301", check=False) == "20241301"
    assert format_abap_date("abcdefgh", check=False) == "abcdefgh"


def test_datetime_is_not_accepted_as_a_date():
    with pytest.raises(TypeError, match="date value required"):
        format_abap_date(datetime(2024, 1, 1))


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (time(12, 34, 56), "123456"),
        ("123456", "123456"),
        ("240000", "240000"),
    ],
)
def test_format_time_with_strict_check_disabled(value, expected):
    # 240000 is the documented server compatibility case from PyRFC issue #336.
    check = value != "240000"
    assert format_abap_time(value, check=check) == expected


def test_format_time_strict_check_rejects_240000():
    with pytest.raises(TypeError, match="time value required"):
        format_abap_time("240000")


@pytest.mark.parametrize("value", ["12345", "126060", "abcdef", 123])
def test_format_time_rejects_invalid_values(value):
    with pytest.raises(TypeError, match="time value required"):
        format_abap_time(value)


def test_parse_initial_and_empty_dates():
    assert parse_abap_date("00000000") == ""
    assert parse_abap_date("") == ""
    assert parse_abap_date("00000000", dtime=True) is None
    assert parse_abap_date("", dtime=True) is None


def test_parse_date_with_and_without_dtime():
    assert parse_abap_date("20240229") == "20240229"
    assert parse_abap_date("20240229", dtime=True) == date(2024, 2, 29)


def test_parse_initial_and_empty_times():
    assert parse_abap_time("") == ""
    assert parse_abap_time("", dtime=True) is None
    assert parse_abap_time("000000") == "000000"
    assert parse_abap_time("000000", dtime=True) == time(0, 0)


def test_parse_time_with_and_without_dtime():
    assert parse_abap_time("123456") == "123456"
    assert parse_abap_time("123456", dtime=True) == time(12, 34, 56)


def test_parse_preserves_space_padded_date_when_not_using_dtime():
    assert parse_abap_date("        ") == "        "
    with pytest.raises(ValueError):
        parse_abap_date("        ", dtime=True)
