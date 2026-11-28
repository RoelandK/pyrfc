# Background RFC Server

## Configuration

Create an RFC destination in transaction `SM59`:

- Connection type: TCP/IP
- Name: `NWRFC_SERVER_OS`
- Select the basXML serializer under Special Options

Configure bgRFC queues in transaction `SBGRFCCONF`:

- Define the scheduler app server and destination.
- Define the scheduler destination.
- Configure inbound destination prefixes for queue names. Queue names without a
  matching prefix are processed as standard RFC queues.

## Python configuration

Use environment variables or a local `sapnwrfc.ini` file. Do not commit real
credentials or internal hostnames.

Example environment variables:

```powershell
$env:SAP_ASHOST = "sap.example.com"
$env:SAP_SYSNR = "00"
$env:SAP_CLIENT = "001"
$env:SAP_USER = "RFCUSER"
$env:SAP_PASSWD = "..."
$env:SAP_GWHOST = "sap.example.com"
$env:SAP_GWSERV = "3300"
$env:SAP_PROGRAM_ID = "PYRFC_BGRFC"
```

## Test

Start the Python server:

```powershell
python examples/server/bgrfc_server.py
```

Run the ABAP test report `z_nwrfc_server_bgrfc` with parameters that match your
system:

- `QNAME_O`: outbound queue name
- `QNAME_IN`: inbound queue name
- `RFCDEST`: `NWRFC_SERVER_OS`
- `LOCK_OUT`: optional queue lock
- `LOCK_IN`: optional queue lock

Use transaction `SBGRFCMON` to inspect the outbound queue. Delete the queue lock
when you are ready to submit the unit to Python.

After execution, check the `TCPIC` table in ABAP.
