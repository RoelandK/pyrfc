# PyRFC

Python bindings for the SAP NetWeaver RFC SDK.

This repository is a maintained fork of SAP's archived
[PyRFC](https://github.com/SAP-archive/PyRFC). It keeps the same public API and
updates the build for current Python versions and SAP NW RFC SDK 7.50 Patch
Level 20.

## Status

| Component      | Supported version        |
| -------------- | ------------------------ |
| Python         | 3.10 to 3.14             |
| Cython         | 3.1 or newer             |
| SAP NW RFC SDK | 7.50 Patch Level 20      |
| License        | Apache-2.0 for this fork |

The SAP NW RFC SDK is separate proprietary software. It is not included in this
repository or in the PyRFC wheel.

## Features

- Call remote enabled ABAP function modules from Python.
- Expose Python functions to ABAP through an RFC server.
- Convert ABAP structures, tables, dates, times, decimals and binary values to
  Python types.
- Stateful and stateless client connections.
- Sequential calls and parallel calls through separate clients.
- tRFC, qRFC and bgRFC units.
- SNC and WebSocket RFC through the underlying SAP SDK.
- Throughput monitoring.
- PL20 bulk table handling.
- PL20 server context with session IDs, transaction IDs and bgRFC queue names.
- Extended server and network timing counters.

## PL20 additions in this fork

Bulk table handling is enabled by default. Input tables use
`RfcReserveCapacity`, `RfcAppendNewRows` and `RfcGetStructureByIndex`. Output
tables use `RfcGetStructureByIndex` instead of moving and deleting the current
row.

You can control it per connection or per call:

```python
conn = pyrfc.Connection(..., config={"table_bulk": True})

result = conn.call(
    "Z_BULK_UPSERT",
    options={"table_bulk": True, "timeout": 120},
    IT_ROWS=rows,
)
```

Set `table_bulk` to `False` to use the older row by row path.

Inbound server handlers receive these additional context fields:

```python
def handler(request_context=None, **params):
    context = request_context["server_context"]
    print(context["session_id"])
    print(context.get("tid"))
    print(context.get("queue_names", []))
    return {}
```

`Throughput.stats` keeps the original seven counters. Use
`Throughput.stats_extended` to add `serverTime`, `networkReadingTime` and
`networkWritingTime`.

`pyrfc.configure_transport(...)` configures process wide WebSocket,
cipher suite, timeout, CPIC keepalive and socket trace settings.

See [PL20_FEATURES.md](PL20_FEATURES.md) and [doc/pl20.rst](doc/pl20.rst) for
details.

## Installation

### 1. Install the SAP NW RFC SDK

Download the official SDK from the
[SAP NW RFC SDK page](https://support.sap.com/en/product/connectors/nwrfcsdk.html).

- SAP Note 2573790 covers download and installation.
- SAP Note 1037575 covers missing download authorization.
- An SAP S-user with software download authorization is required.

The SDK directory must contain `include/sapnwrfc.h` and the Windows import
libraries `sapnwrfc.lib` and `libsapucum.lib` under `lib`.

### 2. Install PyRFC

The original `pyrfc` releases on PyPI were yanked when SAP archived the project.
Use the wheel attached to this repository's release:

```powershell
python -m pip install pyrfc-3.4.0-cp313-cp313-win_amd64.whl
```

Release page:

https://github.com/RoelandK/pyrfc/releases/tag/v3.4.0

The current wheel is for CPython 3.13 on Windows x64. Other Python versions can
be built from source.

### 3. Configure the SDK path

Set `SAPNWRFC_HOME` to the SDK root before importing PyRFC:

```powershell
$env:SAPNWRFC_HOME = "C:\path\to\nwrfcsdk"
```

The directory should look like this:

```text
nwrfcsdk/
  include/
    sapnwrfc.h
    sapucrfc.h
  lib/
    sapnwrfc.lib
    libsapucum.lib
    sapnwrfc.dll
    libsapucum.dll
```

The wheel does not contain SAP's DLLs. The SDK must also be installed on any
machine where the wheel is used.

## Quick start

```python
import pyrfc

with pyrfc.Connection(
    ashost="sap.example.com",
    sysnr="00",
    client="001",
    user="RFCUSER",
    passwd="secret",
    lang="EN",
) as conn:
    result = conn.call("STFC_CONNECTION", REQUTEXT="Hello SAP")
    print(result["ECHOTEXT"])
```

ABAP structures map to dictionaries. ABAP tables map to lists of dictionaries.

```python
result = conn.call(
    "STFC_STRUCTURE",
    IMPORTSTRUCT={"RFCFLOAT": 1.25, "RFCCHAR1": "A"},
    RFCTABLE=[{"RFCINT4": 1}, {"RFCINT4": 2}],
)
print(result["ECHOSTRUCT"])
print(result["RFCTABLE"])
```

Connection parameters can also be supplied through a dictionary:

```python
params = {
    "ashost": "sap.example.com",
    "sysnr": "00",
    "client": "001",
    "user": "RFCUSER",
    "passwd": "secret",
    "lang": "EN",
}
conn = pyrfc.Connection(**params)
```

## RFC server example

```python
from pyrfc import Server


def stfc_connection(request_context=None, REQUTEXT=""):
    return {"ECHOTEXT": REQUTEXT}


server = Server(
    {"gwhost": "sap.example.com", "gwserv": "3300", "program_id": "PYRFC"},
    {"ashost": "sap.example.com", "sysnr": "00", "client": "001",
     "user": "RFCUSER", "passwd": "secret"},
)
server.add_function("STFC_CONNECTION", stfc_connection)
server.start()

try:
    input("Press Enter to stop the server")
finally:
    server.stop()
```

The ABAP gateway must have a matching registered program destination.

## Examples

| File                                | Topic                                            |
| ----------------------------------- | ------------------------------------------------ |
| `examples/clientStfcStructure.py`   | Basic client call with structures and tables     |
| `examples/serverStfcConnection.py`  | Basic Python RFC server                          |
| `examples/pl20_bulk_tables.py`      | Bulk table writes, reads and throughput counters |
| `examples/pl20_bulk_paging.py`      | Paged table reads and bulk versus legacy timing  |
| `examples/pl20_bulk_server.py`      | Inbound bulk table server and request context    |
| `examples/pl20_bgrfc_units.py`      | tRFC, qRFC and bgRFC units                       |
| `examples/pl20_server_transport.py` | Transport configuration and WebSocket setup      |

See [examples/README.md](examples/README.md) for environment variables and run
instructions.

## Configuration

Client connection options include:

- `rstrip`
- `dtime`
- `return_import_params`
- `check_date`
- `check_time`
- `timeout`
- `table_bulk`

Per call options include `not_requested`, `timeout` and `table_bulk`.

```python
conn = pyrfc.Connection(
    ...,
    config={"dtime": True, "table_bulk": True, "timeout": 60},
)

result = conn.call(
    "BAPI_USER_GET_DETAIL",
    options={"table_bulk": False},
    USERNAME="DEMO",
)
```

## Build from source

Install Python 3.10 or newer, a C++ compiler and the SAP NW RFC SDK.

```powershell
$env:SAPNWRFC_HOME = "C:\path\to\nwrfcsdk"
$env:PYRFC_BUILD_CYTHON = "yes"
python -m pip install .
```

Build a wheel:

```powershell
python -m pip install build
python -m build --wheel
```

Build an sdist without the SDK:

```powershell
python -m build --sdist
```

The SDK is only required for the extension build. Metadata and sdist creation
work without it.

## Tests

Run the tests that do not need the SDK or an ABAP system:

```powershell
$env:PYTHONPATH = "src"
python -m pytest tests/unit
```

Run live tests after installing the SDK and setting the `SAP_*` environment
variables:

```powershell
$env:SAPNWRFC_HOME = "C:\path\to\nwrfcsdk"
$env:SAP_ASHOST = "sap.example.com"
$env:SAP_SYSNR = "00"
$env:SAP_CLIENT = "001"
$env:SAP_USER = "RFCUSER"
$env:SAP_PASSWD = "..."
$env:PYRFC_RUN_INTEGRATION = "1"
python -m pytest tests/integration
```

Current verification for this fork:

- 45 no SDK unit tests pass.
- CI runs on Python 3.10 to 3.14.
- The PL20 API audit covers 129 SDK functions with no ABI breaking differences.
- Generated C++ compiles against PL20 stub headers.
- The Windows CPython 3.13 wheel builds and imports against SDK PL20.
- Live ABAP tests require a real SAP system and are not part of the no SDK test
  run.

## Reporting bugs

Use GitHub Issues:

https://github.com/RoelandK/pyrfc/issues

A useful report contains:

1. A short summary of the problem.
2. Python version and operating system.
3. PyRFC version and SDK version.
4. The ABAP function module and its interface, if the problem is a call.
5. A minimal script that reproduces the problem.
6. Expected and actual results.
7. A sanitized RFC trace or compiler output when relevant.

Get version information with:

```python
import sys
import pyrfc

print(sys.version)
print(pyrfc.__version__)
print(pyrfc.get_nwrfclib_version())
```

Do not post passwords, S-user credentials, SAP tickets, customer data or full
production traces. Redact hostnames and user names when needed.

For a possible security issue, use GitHub's private vulnerability reporting if
it is enabled for this repository. Otherwise contact the maintainer privately
instead of opening a public issue.

## Support and contributions

Issues and pull requests are welcome:

- Issues: https://github.com/RoelandK/pyrfc/issues
- Pull requests: https://github.com/RoelandK/pyrfc/pulls

For bug reports, follow the checklist above. For code changes, keep the change
focused and add tests where possible.

## License

This fork is licensed under Apache-2.0. See [LICENSE](LICENSE).

The SAP NetWeaver RFC SDK is licensed separately by SAP and is not covered by
this repository's license.

## Credits

The original PyRFC project was developed by SAP and contributors. This fork
keeps the upstream history and authors intact.
