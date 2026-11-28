# SPDX-License-Identifier: Apache-2.0

"""Opt-in gates for tests that need the proprietary SDK and a live ABAP system."""

import os

import pytest

if os.environ.get("PYRFC_RUN_INTEGRATION") != "1":
    pytest.skip(
        "live SAP integration tests are opt-in; set PYRFC_RUN_INTEGRATION=1 "
        "after configuring the SAP_* environment variables",
        allow_module_level=True,
    )

required = ("SAP_ASHOST", "SAP_SYSNR", "SAP_CLIENT", "SAP_USER", "SAP_PASSWD")
missing = [name for name in required if not os.environ.get(name)]
if missing:
    pytest.skip(
        "missing integration environment variables: " + ", ".join(missing),
        allow_module_level=True,
    )

import pyrfc  # noqa: E402

if pyrfc._extension_error is not None:
    pytest.skip(
        f"SAP NW RFC SDK extension unavailable: {pyrfc._extension_error}",
        allow_module_level=True,
    )


def pytest_collection_modifyitems(items):
    for item in items:
        item.add_marker(pytest.mark.sdk)
        item.add_marker(pytest.mark.integration)
