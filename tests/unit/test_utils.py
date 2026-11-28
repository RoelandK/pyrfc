# SPDX-License-Identifier: Apache-2.0

from enum import Enum

from pyrfc._utils import enum_names, enum_values


class Example(Enum):
    FIRST = 1
    SECOND = 2


def test_enum_names():
    assert enum_names(Example) == {"FIRST", "SECOND"}


def test_enum_values():
    assert enum_values(Example) == {1, 2}
