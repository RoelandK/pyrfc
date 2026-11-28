# SPDX-FileCopyrightText: 2013 SAP SE Srdjan Boskovic <srdjan.boskovic@sap.com>
#
# SPDX-License-Identifier: Apache-2.0

"""ABAP DATE/TIME conversion helpers, kept pure Python so they are testable.

These functions preserve the behaviour previously implemented inline in
``_cyrfc.pyx``. In particular, an initial DATE reads as ``""`` (or ``None`` with
``dtime=True``), while an initial TIME reads as ``"000000"`` (or midnight with
``dtime=True``).
"""

from datetime import date, datetime, time


def format_abap_date(value: date | str, *, check: bool = True) -> str:
    """Convert a Python date or ABAP ``DATS`` string to its eight-digit form."""
    if type(value) is date:
        return f"{value.year:04d}{value.month:02d}{value.day:02d}"
    if type(value) is not str:
        raise TypeError("date value required")
    if check:
        if len(value) != 8:
            raise TypeError("date value required")
        if value.strip():
            try:
                date(int(value[:4]), int(value[4:6]), int(value[6:8]))
            except (TypeError, ValueError) as exc:
                raise TypeError("date value required") from exc
    return value


def format_abap_time(value: time | str, *, check: bool = True) -> str:
    """Convert a Python time or ABAP ``TIMS`` string to its six-digit form."""
    if type(value) is time:
        return f"{value.hour:02d}{value.minute:02d}{value.second:02d}"
    if type(value) is not str:
        raise TypeError("time value required")
    if check:
        if len(value) != 6:
            raise TypeError("time value required")
        if value.rstrip():
            try:
                time(int(value[:2]), int(value[2:4]), int(value[4:6]))
            except (TypeError, ValueError) as exc:
                raise TypeError("time value required") from exc
    return value


def parse_abap_date(value: str, *, dtime: bool = False) -> date | str | None:
    """Convert an ABAP ``DATS`` value using PyRFC's ``dtime`` semantics."""
    if value == "00000000" or not value:
        return None if dtime else ""
    if dtime:
        return datetime.strptime(value, "%Y%m%d").date()
    return value


def parse_abap_time(value: str, *, dtime: bool = False) -> time | str | None:
    """Convert an ABAP ``TIMS`` value using PyRFC's ``dtime`` semantics."""
    if not value:
        return None if dtime else ""
    if dtime:
        return datetime.strptime(value, "%H%M%S").time()
    return value
