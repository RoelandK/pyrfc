# PL20 API feature branch

Branch: `feature/pl20-api`

## Implemented

### Bulk tables

- New `table_bulk` connection/server option, default `True`.
- New per-call `options={"table_bulk": True|False}` override.
- Input tables use `RfcReserveCapacity`, `RfcAppendNewRows` and
  `RfcGetStructureByIndex`.
- Output tables use `RfcGetStructureByIndex`; the legacy move/delete path remains
  available with `table_bulk=False`.
- Added `RfcCloneTable` and `RfcGetTableByIndex` declarations for follow-up work.

Examples:

- `examples/pl20_bulk_tables.py`
- `examples/pl20_bulk_paging.py`
- `examples/pl20_bulk_server.py`
- `examples/pl20_bgrfc_units.py`
- `examples/pl20_server_transport.py`
- `examples/README.md`
- `doc/pl20.rst`

### Server context

Inbound handlers now receive:

- `session_id`;
- `tid` for tRFC/qRFC;
- `queue_names` for bgRFC units.

### Diagnostics

- `Throughput.stats_extended` adds `serverTime`, `networkReadingTime` and
  `networkWritingTime`.
- The original seven-key `Throughput.stats` contract is unchanged.

### Transport/security configuration

`pyrfc.configure_transport(...)` exposes PL20 WebSocket ping/pong, cipher-suite,
logon/message-server timeout, CPIC keepalive/pong and socket-trace settings.

## Verification

- 45 no-SDK unit tests pass.
- Ruff, formatting and Cython lint pass.
- PL20 audit now covers 129 bound SDK functions with zero ABI-breaking
  differences.
- Generated C++ compiles in syntax-only mode against PL20 stub headers.
- Live integration tests were added in `tests/integration/test_pl20.py`, but no
  SDK/ABAP system was available to execute them.

## Deliberately deferred

- Direct DECFLOAT16/34 conversion requires the SDK's compiler-specific decimal
  types and live round-trip tests; PyRFC's existing string conversion remains.
- SDK-level authentication/password-change handlers require additional callback
  and credential-handle semantics; the existing Python authentication callback
  remains unchanged.
- Server connection-monitor and session-event APIs are useful for observability
  but need a larger public data model and live validation.
