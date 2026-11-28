# PyRFC examples

## PL20 features

These examples require the `feature/pl20-api` branch and SAP NW RFC SDK 7.50
PL20. They do not connect when imported; run them only after setting the listed
environment variables.

| Example                    | Demonstrates                                                                   |
| -------------------------- | ------------------------------------------------------------------------------ |
| `pl20_bulk_tables.py`      | Sending and receiving large tables; `table_bulk` per call; throughput counters |
| `pl20_bulk_paging.py`      | Paged `RFC_READ_TABLE` reads and bulk-vs-legacy timing                         |
| `pl20_bulk_server.py`      | Inbound Python RFC server, bulk table echo, session/queue context              |
| `pl20_bgrfc_units.py`      | Classic tRFC/qRFC and PL20 bgRFC submission/confirmation                       |
| `pl20_server_transport.py` | `configure_transport`, wsRFC connection and server context                     |

Common connection variables:

```powershell
$env:SAP_ASHOST = "sap.example.com"
$env:SAP_SYSNR = "00"
$env:SAP_CLIENT = "001"
$env:SAP_USER = "RFCUSER"
$env:SAP_PASSWD = "..."
$env:SAP_LANG = "EN"
```

Server examples additionally need `SAP_GWHOST`, `SAP_GWSERV` and
`SAP_PROGRAM_ID`. bgRFC needs `SAP_BGRFC_QUEUE`; qRFC can use `SAP_QUEUE`.

Run an example with the same interpreter that has the built PyRFC wheel:

```powershell
python examples/pl20_bulk_paging.py
```
