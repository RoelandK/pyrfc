# SPDX-FileCopyrightText: 2013 SAP SE Srdjan Boskovic <srdjan.boskovic@sap.com>
#
# SPDX-License-Identifier: Apache-2.0

"""pyrfc package."""

import os
from contextlib import suppress
from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version(__name__)
except PackageNotFoundError:
    # Allows source-tree lint/unit-test jobs to run without building the
    # proprietary-SDK extension. Installed packages always take the first path.
    __version__ = "0.0.0"
__version_info__ = tuple(__version__.split("."))

if os.name == "nt":
    # add SAP NWRFC SDK to DLL pth
    with suppress(Exception):
        os.add_dll_directory(os.path.join(os.environ["SAPNWRFC_HOME"], "lib"))

from pyrfc._exception import (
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

_extension_error = None
try:
    from pyrfc._cyrfc import (
        Connection,
        ConnectionParameters,
        Decimal,
        FunctionDescription,
        RCStatus,
        RfcFieldType,
        RfcParameterDirection,
        Server,
        Throughput,
        TypeDescription,
        UnitCallType,
        UnitState,
        cancel_connection,
        configure_transport,
        get_nwrfclib_version,
        language_iso_to_sap,
        language_sap_to_iso,
        reload_ini_file,
        set_cryptolib_path,
        set_ini_file_directory,
        set_locale_radix,
    )
except Exception as ex:
    # Importing the exception/configuration/conversion helpers must remain
    # possible on machines without the SAP SDK. The actual RFC API is absent,
    # and callers inspecting the module can see why via _extension_error.
    _extension_error = ex

__all__ = [
    "ABAPApplicationError",
    "ABAPRuntimeError",
    "CommunicationError",
    "ExternalApplicationError",
    "ExternalAuthorizationError",
    "ExternalRuntimeError",
    "LogonError",
    "RFCError",
    "RFCLibError",
]

if _extension_error is None:
    __all__ += [
        "Connection",
        "ConnectionParameters",
        "Decimal",
        "FunctionDescription",
        "RCStatus",
        "RfcFieldType",
        "RfcParameterDirection",
        "Server",
        "Throughput",
        "TypeDescription",
        "UnitCallType",
        "UnitState",
        "cancel_connection",
        "configure_transport",
        "get_nwrfclib_version",
        "language_iso_to_sap",
        "language_sap_to_iso",
        "reload_ini_file",
        "set_cryptolib_path",
        "set_ini_file_directory",
        "set_locale_radix",
    ]

__author__ = "SAP SE"
__email__ = "srdjan.boskovic@sap.com"
