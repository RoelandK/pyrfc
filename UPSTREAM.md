# Upstream / PR-ready summary

SAP's PyRFC repository is archived, so these changes need a maintained fork or a
new package home rather than a normal upstream merge.

## Suggested commit split

1. **build: modernize PEP 517/621 packaging**
   - Python 3.10–3.14, Cython 3.1+, PEP 639 license metadata.
   - SDK check only in `build_ext`; metadata/sdist work without `SAPNWRFC_HOME`.
   - Remove legacy Windows `PYTHONSOURCE` / PCbuild assumptions.

2. **fix: align Cython declarations with NW RFC SDK 7.50 PL20**
   - Add `RFC_SERVER_CONTEXT.queueNamesCount` and `queueNames`.
   - Const-correct server callback typedefs.
   - `RfcCreateServer` returns `RFC_SERVER_HANDLE`.
   - Add new error groups and field types; robust unknown-group fallback.

3. **refactor: extract option and DATE/TIME helpers**
   - Pure-Python `_config.py` and `_convert.py`, preserving public behaviour.
   - Replace deprecated `datetime.utcnow()`.
   - Fix `sncName`/`ssoTicket` tuple assignment.

4. **test: separate no-SDK unit tests from live integration tests**
   - 44 unit tests, opt-in integration suite, typed public surface.
   - CI quality matrix, PL20 audit and manual SDK build workflow.

## Evidence to attach

- `PL20_AUDIT.md`: 112 SDK functions checked, zero ABI-breaking differences.
- Generated C++ compiles in syntax-only mode against PL20 stub headers.
- 44 unit tests pass on Windows / CPython 3.13.3.
- sdist builds without the SDK; wheel build fails with the intended SDK error.

## Before a public release

- Run the SDK build workflow on a self-hosted runner with SAP NW RFC SDK 7.50
  PL20 installed.
- Run `tests/integration` against a disposable ABAP system.
- Decide a new package name or obtain ownership of the yanked `pyrfc` project.
- Establish maintainership, an SDK-access policy and a release process.
