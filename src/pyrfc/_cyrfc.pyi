from collections.abc import Callable, Iterable, Mapping, Sequence
from decimal import Decimal
from enum import Enum
from types import TracebackType
from typing import Any

class RfcParameterDirection(Enum):
    RFC_IMPORT = 1
    RFC_EXPORT = 2
    RFC_CHANGING = 3
    RFC_TABLES = 7

class RfcFieldType(Enum):
    RFCTYPE_CHAR = 0
    RFCTYPE_DATE = 1
    RFCTYPE_BCD = 2
    RFCTYPE_TIME = 3
    RFCTYPE_BYTE = 4
    RFCTYPE_TABLE = 5
    RFCTYPE_NUM = 6
    RFCTYPE_FLOAT = 7
    RFCTYPE_INT = 8
    RFCTYPE_INT2 = 9
    RFCTYPE_INT1 = 10
    RFCTYPE_NULL = 14
    RFCTYPE_ABAPOBJECT = 16
    RFCTYPE_STRUCTURE = 17
    RFCTYPE_DECF16 = 23
    RFCTYPE_DECF34 = 24
    RFCTYPE_XMLDATA = 28
    RFCTYPE_STRING = 29
    RFCTYPE_XSTRING = 30
    RFCTYPE_INT8 = 31
    RFCTYPE_UTCLONG = 32
    RFCTYPE_UTCSECOND = 33
    RFCTYPE_UTCMINUTE = 34
    RFCTYPE_DTDAY = 35
    RFCTYPE_DTWEEK = 36
    RFCTYPE_DTMONTH = 37
    RFCTYPE_TSECOND = 38
    RFCTYPE_TMINUTE = 39
    RFCTYPE_CDAY = 40
    RFCTYPE_BOX = 41
    RFCTYPE_GENERIC_BOX = 42

class UnitState(Enum):
    not_found = 0
    in_process = 1
    committed = 2
    rolled_back = 3
    confirmed = 4
    created = 5
    executed = 6

class RCStatus(Enum):
    OK = 0
    RFC_NOT_FOUND = 17
    RFC_EXTERNAL_FAILURE = 15
    RFC_EXECUTED = 16

class UnitCallType(Enum):
    synchronous = 0
    transactional = 1
    queued = 2
    background_unit = 3

class ConnectionParameters:
    def __init__(self, **params: str | int) -> None: ...
    def free(self) -> None: ...

class TypeDescription:
    name: str
    nuc_length: int
    uc_length: int
    fields: list[dict[str, Any]]
    def __init__(self, name: str, nuc_length: int, uc_length: int) -> None: ...
    def add_field(
        self,
        name: str,
        field_type: RfcFieldType,
        nuc_length: int,
        uc_length: int,
        nuc_offset: int,
        uc_offset: int,
        decimals: int = 0,
        type_description: TypeDescription | None = None,
    ) -> dict[str, Any]: ...

class FunctionDescription:
    name: str
    parameters: list[dict[str, Any]]
    def __init__(self, name: str) -> None: ...
    def add_parameter(
        self,
        name: str,
        parameter_type: RfcFieldType,
        direction: RfcParameterDirection,
        nuc_length: int,
        uc_length: int,
        decimals: int = 0,
        default_value: str = "",
        parameter_text: str = "",
        optional: bool = False,
        type_description: TypeDescription | None = None,
    ) -> dict[str, Any]: ...

class Connection:
    def __init__(
        self, config: Mapping[str, Any] | None = None, **params: str | int
    ) -> None: ...
    @property
    def version(self) -> dict[str, int | str]: ...
    @property
    def options(self) -> dict[str, Any]: ...
    @property
    def handle(self) -> int | None: ...
    @property
    def alive(self) -> bool: ...
    def __bool__(self) -> bool: ...
    def __enter__(self) -> Connection: ...
    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None: ...
    def free(self) -> None: ...
    def open(self) -> None: ...
    def reopen(self) -> None: ...
    def close(self) -> None: ...
    def cancel(self) -> None: ...
    def ping(self) -> None: ...
    def reset_server_context(self) -> None: ...
    def get_connection_attributes(self) -> dict[str, Any]: ...
    def is_valid(self) -> bool: ...
    def get_function_description(self, func_name: str) -> FunctionDescription: ...
    def call(
        self, func_name: str, options: Mapping[str, Any] | None = None, **params: Any
    ) -> dict[str, Any]: ...
    def type_desc_get(self, type_name: str) -> TypeDescription: ...
    def type_desc_remove(self, sysid: str, type_name: str) -> None: ...
    def func_desc_remove(self, sysid: str, func_name: str) -> None: ...
    def initialize_unit(self, background: bool = True) -> dict[str, Any]: ...
    def fill_and_submit_unit(
        self,
        unit: dict[str, Any] | str,
        calls: Iterable[tuple[str, Mapping[str, Any]]],
        queue_names: Sequence[str] | None = None,
        attributes: Mapping[str, Any] | None = None,
    ) -> dict[str, Any] | int | None: ...
    def get_unit_state(self, unit: dict[str, Any] | str) -> str: ...
    def destroy_unit(self, unit: dict[str, Any] | str) -> str | None: ...
    def confirm_unit(self, unit: dict[str, Any] | str) -> None: ...

class Server:
    def __init__(
        self,
        server_params: Mapping[str, Any],
        client_params: Mapping[str, Any],
        config: Mapping[str, Any] | None = None,
    ) -> None: ...
    @property
    def transaction_handlers(self) -> dict[str, Callable[..., Any]]: ...
    @property
    def transaction_handlers_count(self) -> int: ...
    @property
    def bgrfc_handlers(self) -> dict[str, Callable[..., Any]]: ...
    @property
    def bgrfc_handlers_count(self) -> int: ...
    @property
    def server_handle(self) -> int | None: ...
    @property
    def alive(self) -> bool: ...
    @property
    def options(self) -> dict[str, Any]: ...
    def __bool__(self) -> bool: ...
    def transaction_rfc_init(
        self,
        sysId: str | None = None,
        transactionHandler: Callable[..., Any] | None = None,
    ) -> None: ...
    def bgrfc_init(
        self, sysId: str | None = None, bgRfcHandler: Callable[..., Any] | None = None
    ) -> None: ...
    def add_function(self, func_name: str, callback: Callable[..., Any]) -> None: ...
    def serve(self) -> None: ...
    def start(self) -> None: ...
    def stop(self) -> None: ...
    def close(self) -> None: ...
    def get_server_attributes(self) -> dict[str, Any]: ...

class Throughput:
    def __init__(self, connections: Iterable[Connection] | None = None) -> None: ...
    @property
    def connections(self) -> list[Connection]: ...
    @property
    def stats(self) -> dict[str, Any]: ...
    @property
    def stats_extended(self) -> dict[str, Any]: ...
    def setOnConnection(self, connection: Connection) -> None: ...
    def getFromConnection(self, connection: Connection) -> Throughput: ...
    def removeFromConnection(self, connection: Connection) -> None: ...
    def reset(self) -> None: ...
    def __enter__(self) -> Throughput: ...
    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None: ...

def cancel_connection(client_connection: Connection) -> None: ...
def configure_transport(**options: int | str) -> None: ...
def get_nwrfclib_version() -> dict[str, int | str]: ...
def language_iso_to_sap(lang_iso: str) -> str: ...
def language_sap_to_iso(lang_sap: str) -> str: ...
def reload_ini_file() -> None: ...
def set_cryptolib_path(path_name: str) -> None: ...
def set_ini_file_directory(path_name: str) -> None: ...
def set_locale_radix(value: str | None = None) -> str: ...

__all__ = [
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
