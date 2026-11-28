# PL20 API compatibility audit (SAP NW RFC SDK 7.50 PL20)

PyRFC binds **129** SDK functions: **76** identical, **53** qualifier-only/alias-only differences, **0** ABI-breaking differences.

## Functions

| Symbol | Status | PyRFC declaration | PL20 declaration |
| --- | --- | --- | --- |
| **RfcAddParameter** | qualifier-only (ABI compatible) | `RFC_RC RfcAddParameter(RFC_FUNCTION_DESC_HANDLE, RFC_PARAMETER_DESC*, RFC_ERROR_INFO*)` | `RFC_RC RfcAddParameter(RFC_FUNCTION_DESC_HANDLE, const RFC_PARAMETER_DESC*, RFC_ERROR_INFO*)` |
| **RfcAddTypeField** | qualifier-only (ABI compatible) | `RFC_RC RfcAddTypeField(RFC_TYPE_DESC_HANDLE, RFC_FIELD_DESC*, RFC_ERROR_INFO*)` | `RFC_RC RfcAddTypeField(RFC_TYPE_DESC_HANDLE, const RFC_FIELD_DESC*, RFC_ERROR_INFO*)` |
| RfcAppendNewRow | same | `RFC_STRUCTURE_HANDLE RfcAppendNewRow(RFC_TABLE_HANDLE, RFC_ERROR_INFO*)` | `RFC_STRUCTURE_HANDLE RfcAppendNewRow(RFC_TABLE_HANDLE, RFC_ERROR_INFO*)` |
| RfcAppendNewRows | same | `RFC_RC RfcAppendNewRows(RFC_TABLE_HANDLE, unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcAppendNewRows(RFC_TABLE_HANDLE, unsigned, RFC_ERROR_INFO*)` |
| RfcCancel | same | `RFC_RC RfcCancel(RFC_CONNECTION_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcCancel(RFC_CONNECTION_HANDLE, RFC_ERROR_INFO*)` |
| RfcCloneTable | same | `RFC_TABLE_HANDLE RfcCloneTable(RFC_TABLE_HANDLE, RFC_ERROR_INFO*)` | `RFC_TABLE_HANDLE RfcCloneTable(RFC_TABLE_HANDLE, RFC_ERROR_INFO*)` |
| RfcCloseConnection | same | `RFC_RC RfcCloseConnection(RFC_CONNECTION_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcCloseConnection(RFC_CONNECTION_HANDLE, RFC_ERROR_INFO*)` |
| RfcConfirmTransaction | same | `RFC_RC RfcConfirmTransaction(RFC_TRANSACTION_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcConfirmTransaction(RFC_TRANSACTION_HANDLE, RFC_ERROR_INFO*)` |
| RfcConfirmUnit | same | `RFC_RC RfcConfirmUnit(RFC_CONNECTION_HANDLE, RFC_UNIT_IDENTIFIER*, RFC_ERROR_INFO*)` | `RFC_RC RfcConfirmUnit(RFC_CONNECTION_HANDLE, RFC_UNIT_IDENTIFIER*, RFC_ERROR_INFO*)` |
| RfcCreateFunction | same | `RFC_FUNCTION_HANDLE RfcCreateFunction(RFC_FUNCTION_DESC_HANDLE, RFC_ERROR_INFO*)` | `RFC_FUNCTION_HANDLE RfcCreateFunction(RFC_FUNCTION_DESC_HANDLE, RFC_ERROR_INFO*)` |
| **RfcCreateFunctionDesc** | qualifier-only (ABI compatible) | `RFC_FUNCTION_DESC_HANDLE RfcCreateFunctionDesc(SAP_UC*, RFC_ERROR_INFO*)` | `RFC_FUNCTION_DESC_HANDLE RfcCreateFunctionDesc(SAP_UC const*, RFC_ERROR_INFO*)` |
| **RfcCreateServer** | qualifier-only (ABI compatible) | `RFC_SERVER_HANDLE RfcCreateServer(RFC_CONNECTION_PARAMETER*, unsigned, RFC_ERROR_INFO*)` | `RFC_SERVER_HANDLE RfcCreateServer(RFC_CONNECTION_PARAMETER const*, unsigned, RFC_ERROR_INFO*)` |
| RfcCreateThroughput | same | `RFC_THROUGHPUT_HANDLE RfcCreateThroughput(RFC_ERROR_INFO*)` | `RFC_THROUGHPUT_HANDLE RfcCreateThroughput(RFC_ERROR_INFO*)` |
| **RfcCreateTransaction** | qualifier-only (ABI compatible) | `RFC_TRANSACTION_HANDLE RfcCreateTransaction(RFC_CONNECTION_HANDLE, RFC_TID, SAP_UC*, RFC_ERROR_INFO*)` | `RFC_TRANSACTION_HANDLE RfcCreateTransaction(RFC_CONNECTION_HANDLE, RFC_TID, SAP_UC const*, RFC_ERROR_INFO*)` |
| **RfcCreateTypeDesc** | qualifier-only (ABI compatible) | `RFC_TYPE_DESC_HANDLE RfcCreateTypeDesc(SAP_UC*, RFC_ERROR_INFO*)` | `RFC_TYPE_DESC_HANDLE RfcCreateTypeDesc(SAP_UC const*, RFC_ERROR_INFO*)` |
| **RfcCreateUnit** | qualifier-only (ABI compatible) | `RFC_UNIT_HANDLE RfcCreateUnit(RFC_CONNECTION_HANDLE, RFC_UNITID, const SAP_UC*[], unsigned, RFC_UNIT_ATTRIBUTES*, RFC_UNIT_IDENTIFIER*, RFC_ERROR_INFO*)` | `RFC_UNIT_HANDLE RfcCreateUnit(RFC_CONNECTION_HANDLE, RFC_UNITID, SAP_UC const*[], unsigned, const RFC_UNIT_ATTRIBUTES*, RFC_UNIT_IDENTIFIER*, RFC_ERROR_INFO*)` |
| RfcDeleteCurrentRow | same | `RFC_RC RfcDeleteCurrentRow(RFC_TABLE_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcDeleteCurrentRow(RFC_TABLE_HANDLE, RFC_ERROR_INFO*)` |
| RfcDescribeFunction | same | `RFC_FUNCTION_DESC_HANDLE RfcDescribeFunction(RFC_FUNCTION_HANDLE, RFC_ERROR_INFO*)` | `RFC_FUNCTION_DESC_HANDLE RfcDescribeFunction(RFC_FUNCTION_HANDLE, RFC_ERROR_INFO*)` |
| RfcDestroyFunction | same | `RFC_RC RfcDestroyFunction(RFC_FUNCTION_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcDestroyFunction(RFC_FUNCTION_HANDLE, RFC_ERROR_INFO*)` |
| RfcDestroyFunctionDesc | same | `RFC_RC RfcDestroyFunctionDesc(RFC_FUNCTION_DESC_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcDestroyFunctionDesc(RFC_FUNCTION_DESC_HANDLE, RFC_ERROR_INFO*)` |
| RfcDestroyServer | same | `RFC_RC RfcDestroyServer(RFC_SERVER_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcDestroyServer(RFC_SERVER_HANDLE, RFC_ERROR_INFO*)` |
| RfcDestroyThroughput | same | `RFC_RC RfcDestroyThroughput(RFC_THROUGHPUT_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcDestroyThroughput(RFC_THROUGHPUT_HANDLE, RFC_ERROR_INFO*)` |
| RfcDestroyTransaction | same | `RFC_RC RfcDestroyTransaction(RFC_TRANSACTION_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcDestroyTransaction(RFC_TRANSACTION_HANDLE, RFC_ERROR_INFO*)` |
| RfcDestroyTypeDesc | same | `RFC_RC RfcDestroyTypeDesc(RFC_TYPE_DESC_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcDestroyTypeDesc(RFC_TYPE_DESC_HANDLE, RFC_ERROR_INFO*)` |
| RfcDestroyUnit | same | `RFC_RC RfcDestroyUnit(RFC_UNIT_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcDestroyUnit(RFC_UNIT_HANDLE, RFC_ERROR_INFO*)` |
| RfcGetApplicationTime | same | `RFC_RC RfcGetApplicationTime(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetApplicationTime(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` |
| **RfcGetBytes** | qualifier-only (ABI compatible) | `RFC_RC RfcGetBytes(DATA_CONTAINER_HANDLE, SAP_UC*, SAP_RAW*, unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcGetBytes(DATA_CONTAINER_HANDLE, SAP_UC const*, SAP_RAW*, unsigned, RFC_ERROR_INFO*)` |
| **RfcGetCachedFunctionDesc** | qualifier-only (ABI compatible) | `RFC_FUNCTION_DESC_HANDLE RfcGetCachedFunctionDesc(const SAP_UC*, const SAP_UC*, RFC_ERROR_INFO*)` | `RFC_FUNCTION_DESC_HANDLE RfcGetCachedFunctionDesc(SAP_UC const*, SAP_UC const*, RFC_ERROR_INFO*)` |
| **RfcGetChars** | qualifier-only (ABI compatible) | `RFC_RC RfcGetChars(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_CHAR*, unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcGetChars(DATA_CONTAINER_HANDLE, SAP_UC const*, RFC_CHAR*, unsigned, RFC_ERROR_INFO*)` |
| RfcGetConnectionAttributes | same | `RFC_RC RfcGetConnectionAttributes(RFC_CONNECTION_HANDLE, RFC_ATTRIBUTES*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetConnectionAttributes(RFC_CONNECTION_HANDLE, RFC_ATTRIBUTES*, RFC_ERROR_INFO*)` |
| **RfcGetDate** | qualifier-only (ABI compatible) | `RFC_RC RfcGetDate(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_DATE, RFC_ERROR_INFO*)` | `RFC_RC RfcGetDate(DATA_CONTAINER_HANDLE, SAP_UC const*, RFC_DATE, RFC_ERROR_INFO*)` |
| RfcGetDeserializationTime | same | `RFC_RC RfcGetDeserializationTime(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetDeserializationTime(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` |
| **RfcGetDirectionAsString** | qualifier-only (ABI compatible) | `SAP_UC* RfcGetDirectionAsString(RFC_DIRECTION)` | `const SAP_UC* RfcGetDirectionAsString(RFC_DIRECTION)` |
| RfcGetFieldCount | same | `RFC_RC RfcGetFieldCount(RFC_TYPE_DESC_HANDLE, unsigned*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetFieldCount(RFC_TYPE_DESC_HANDLE, unsigned*, RFC_ERROR_INFO*)` |
| RfcGetFieldDescByIndex | same | `RFC_RC RfcGetFieldDescByIndex(RFC_TYPE_DESC_HANDLE, unsigned, RFC_FIELD_DESC*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetFieldDescByIndex(RFC_TYPE_DESC_HANDLE, unsigned, RFC_FIELD_DESC*, RFC_ERROR_INFO*)` |
| **RfcGetFieldDescByName** | qualifier-only (ABI compatible) | `RFC_RC RfcGetFieldDescByName(RFC_TYPE_DESC_HANDLE, SAP_UC*, RFC_FIELD_DESC*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetFieldDescByName(RFC_TYPE_DESC_HANDLE, SAP_UC const*, RFC_FIELD_DESC*, RFC_ERROR_INFO*)` |
| **RfcGetFloat** | qualifier-only (ABI compatible) | `RFC_RC RfcGetFloat(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_FLOAT*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetFloat(DATA_CONTAINER_HANDLE, SAP_UC const*, RFC_FLOAT*, RFC_ERROR_INFO*)` |
| **RfcGetFunctionDesc** | qualifier-only (ABI compatible) | `RFC_FUNCTION_DESC_HANDLE RfcGetFunctionDesc(RFC_CONNECTION_HANDLE, SAP_UC*, RFC_ERROR_INFO*)` | `RFC_FUNCTION_DESC_HANDLE RfcGetFunctionDesc(RFC_CONNECTION_HANDLE, SAP_UC const*, RFC_ERROR_INFO*)` |
| RfcGetFunctionName | same | `RFC_RC RfcGetFunctionName(RFC_FUNCTION_DESC_HANDLE, RFC_ABAP_NAME, RFC_ERROR_INFO*)` | `RFC_RC RfcGetFunctionName(RFC_FUNCTION_DESC_HANDLE, RFC_ABAP_NAME, RFC_ERROR_INFO*)` |
| **RfcGetInt** | qualifier-only (ABI compatible) | `RFC_RC RfcGetInt(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_INT*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetInt(DATA_CONTAINER_HANDLE, SAP_UC const*, RFC_INT*, RFC_ERROR_INFO*)` |
| **RfcGetInt1** | qualifier-only (ABI compatible) | `RFC_RC RfcGetInt1(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_INT1*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetInt1(DATA_CONTAINER_HANDLE, SAP_UC const*, RFC_INT1*, RFC_ERROR_INFO*)` |
| **RfcGetInt2** | qualifier-only (ABI compatible) | `RFC_RC RfcGetInt2(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_INT2*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetInt2(DATA_CONTAINER_HANDLE, SAP_UC const*, RFC_INT2*, RFC_ERROR_INFO*)` |
| **RfcGetInt8** | qualifier-only (ABI compatible) | `RFC_RC RfcGetInt8(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_INT8*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetInt8(DATA_CONTAINER_HANDLE, SAP_UC const*, RFC_INT8*, RFC_ERROR_INFO*)` |
| RfcGetNetworkReadingTime | same | `RFC_RC RfcGetNetworkReadingTime(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetNetworkReadingTime(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` |
| RfcGetNetworkWritingTime | same | `RFC_RC RfcGetNetworkWritingTime(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetNetworkWritingTime(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` |
| **RfcGetNum** | qualifier-only (ABI compatible) | `RFC_RC RfcGetNum(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_NUM*, unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcGetNum(DATA_CONTAINER_HANDLE, SAP_UC const*, RFC_NUM*, unsigned, RFC_ERROR_INFO*)` |
| RfcGetNumberOfCalls | same | `RFC_RC RfcGetNumberOfCalls(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetNumberOfCalls(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` |
| RfcGetParameterCount | same | `RFC_RC RfcGetParameterCount(RFC_FUNCTION_DESC_HANDLE, unsigned*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetParameterCount(RFC_FUNCTION_DESC_HANDLE, unsigned*, RFC_ERROR_INFO*)` |
| RfcGetParameterDescByIndex | same | `RFC_RC RfcGetParameterDescByIndex(RFC_FUNCTION_DESC_HANDLE, unsigned, RFC_PARAMETER_DESC*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetParameterDescByIndex(RFC_FUNCTION_DESC_HANDLE, unsigned, RFC_PARAMETER_DESC*, RFC_ERROR_INFO*)` |
| **RfcGetParameterDescByName** | qualifier-only (ABI compatible) | `RFC_RC RfcGetParameterDescByName(RFC_FUNCTION_DESC_HANDLE, SAP_UC*, RFC_PARAMETER_DESC*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetParameterDescByName(RFC_FUNCTION_DESC_HANDLE, SAP_UC const*, RFC_PARAMETER_DESC*, RFC_ERROR_INFO*)` |
| **RfcGetRcAsString** | qualifier-only (ABI compatible) | `SAP_UC* RfcGetRcAsString(RFC_RC)` | `const SAP_UC* RfcGetRcAsString(RFC_RC)` |
| RfcGetReceivedBytes | same | `RFC_RC RfcGetReceivedBytes(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetReceivedBytes(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` |
| RfcGetRowCount | same | `RFC_RC RfcGetRowCount(RFC_TABLE_HANDLE, unsigned*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetRowCount(RFC_TABLE_HANDLE, unsigned*, RFC_ERROR_INFO*)` |
| RfcGetSentBytes | same | `RFC_RC RfcGetSentBytes(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetSentBytes(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` |
| RfcGetSerializationTime | same | `RFC_RC RfcGetSerializationTime(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetSerializationTime(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` |
| RfcGetServerAttributes | same | `RFC_RC RfcGetServerAttributes(RFC_SERVER_HANDLE, RFC_SERVER_ATTRIBUTES*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetServerAttributes(RFC_SERVER_HANDLE, RFC_SERVER_ATTRIBUTES*, RFC_ERROR_INFO*)` |
| RfcGetServerContext | same | `RFC_RC RfcGetServerContext(RFC_CONNECTION_HANDLE, RFC_SERVER_CONTEXT*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetServerContext(RFC_CONNECTION_HANDLE, RFC_SERVER_CONTEXT*, RFC_ERROR_INFO*)` |
| **RfcGetServerStateAsString** | qualifier-only (ABI compatible) | `SAP_UC* RfcGetServerStateAsString(RFC_SERVER_STATE)` | `const SAP_UC* RfcGetServerStateAsString(RFC_SERVER_STATE)` |
| RfcGetServerTime | same | `RFC_RC RfcGetServerTime(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetServerTime(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` |
| **RfcGetString** | qualifier-only (ABI compatible) | `RFC_RC RfcGetString(DATA_CONTAINER_HANDLE, SAP_UC*, SAP_UC*, unsigned, unsigned*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetString(DATA_CONTAINER_HANDLE, SAP_UC const*, SAP_UC*, unsigned, unsigned*, RFC_ERROR_INFO*)` |
| **RfcGetStringLength** | qualifier-only (ABI compatible) | `RFC_RC RfcGetStringLength(DATA_CONTAINER_HANDLE, SAP_UC*, unsigned*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetStringLength(DATA_CONTAINER_HANDLE, SAP_UC const*, unsigned*, RFC_ERROR_INFO*)` |
| **RfcGetStructure** | qualifier-only (ABI compatible) | `RFC_RC RfcGetStructure(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_STRUCTURE_HANDLE*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetStructure(DATA_CONTAINER_HANDLE, SAP_UC const*, RFC_STRUCTURE_HANDLE*, RFC_ERROR_INFO*)` |
| RfcGetStructureByIndex | same | `RFC_RC RfcGetStructureByIndex(DATA_CONTAINER_HANDLE, unsigned, RFC_STRUCTURE_HANDLE*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetStructureByIndex(DATA_CONTAINER_HANDLE, unsigned, RFC_STRUCTURE_HANDLE*, RFC_ERROR_INFO*)` |
| **RfcGetTable** | qualifier-only (ABI compatible) | `RFC_RC RfcGetTable(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_TABLE_HANDLE*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetTable(DATA_CONTAINER_HANDLE, SAP_UC const*, RFC_TABLE_HANDLE*, RFC_ERROR_INFO*)` |
| RfcGetTableByIndex | same | `RFC_RC RfcGetTableByIndex(DATA_CONTAINER_HANDLE, unsigned, RFC_TABLE_HANDLE*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetTableByIndex(DATA_CONTAINER_HANDLE, unsigned, RFC_TABLE_HANDLE*, RFC_ERROR_INFO*)` |
| RfcGetThroughputFromConnection | same | `RFC_THROUGHPUT_HANDLE RfcGetThroughputFromConnection(RFC_CONNECTION_HANDLE, RFC_ERROR_INFO*)` | `RFC_THROUGHPUT_HANDLE RfcGetThroughputFromConnection(RFC_CONNECTION_HANDLE, RFC_ERROR_INFO*)` |
| **RfcGetTime** | qualifier-only (ABI compatible) | `RFC_RC RfcGetTime(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_TIME, RFC_ERROR_INFO*)` | `RFC_RC RfcGetTime(DATA_CONTAINER_HANDLE, SAP_UC const*, RFC_TIME, RFC_ERROR_INFO*)` |
| RfcGetTotalTime | same | `RFC_RC RfcGetTotalTime(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetTotalTime(RFC_THROUGHPUT_HANDLE, SAP_ULLONG*, RFC_ERROR_INFO*)` |
| RfcGetTransactionID | same | `RFC_RC RfcGetTransactionID(RFC_CONNECTION_HANDLE, RFC_TID, RFC_ERROR_INFO*)` | `RFC_RC RfcGetTransactionID(RFC_CONNECTION_HANDLE, RFC_TID, RFC_ERROR_INFO*)` |
| **RfcGetTypeAsString** | qualifier-only (ABI compatible) | `SAP_UC* RfcGetTypeAsString(RFCTYPE)` | `const SAP_UC* RfcGetTypeAsString(RFCTYPE)` |
| **RfcGetTypeDesc** | qualifier-only (ABI compatible) | `RFC_TYPE_DESC_HANDLE RfcGetTypeDesc(RFC_CONNECTION_HANDLE, SAP_UC*, RFC_ERROR_INFO*)` | `RFC_TYPE_DESC_HANDLE RfcGetTypeDesc(RFC_CONNECTION_HANDLE, SAP_UC const*, RFC_ERROR_INFO*)` |
| RfcGetTypeLength | same | `RFC_RC RfcGetTypeLength(RFC_TYPE_DESC_HANDLE, unsigned*, unsigned*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetTypeLength(RFC_TYPE_DESC_HANDLE, unsigned*, unsigned*, RFC_ERROR_INFO*)` |
| RfcGetTypeName | same | `RFC_RC RfcGetTypeName(RFC_TYPE_DESC_HANDLE, RFC_ABAP_NAME, RFC_ERROR_INFO*)` | `RFC_RC RfcGetTypeName(RFC_TYPE_DESC_HANDLE, RFC_ABAP_NAME, RFC_ERROR_INFO*)` |
| RfcGetUnitID | same | `RFC_RC RfcGetUnitID(RFC_CONNECTION_HANDLE, RFC_UNITID, RFC_ERROR_INFO*)` | `RFC_RC RfcGetUnitID(RFC_CONNECTION_HANDLE, RFC_UNITID, RFC_ERROR_INFO*)` |
| RfcGetUnitState | same | `RFC_RC RfcGetUnitState(RFC_CONNECTION_HANDLE, RFC_UNIT_IDENTIFIER*, RFC_UNIT_STATE*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetUnitState(RFC_CONNECTION_HANDLE, RFC_UNIT_IDENTIFIER*, RFC_UNIT_STATE*, RFC_ERROR_INFO*)` |
| **RfcGetVersion** | qualifier-only (ABI compatible) | `SAP_UC* RfcGetVersion(unsigned*, unsigned*, unsigned*)` | `const SAP_UC* RfcGetVersion(unsigned*, unsigned*, unsigned*)` |
| **RfcGetXString** | qualifier-only (ABI compatible) | `RFC_RC RfcGetXString(DATA_CONTAINER_HANDLE, SAP_UC*, SAP_RAW*, unsigned, unsigned*, RFC_ERROR_INFO*)` | `RFC_RC RfcGetXString(DATA_CONTAINER_HANDLE, SAP_UC const*, SAP_RAW*, unsigned, unsigned*, RFC_ERROR_INFO*)` |
| RfcInstallAuthorizationCheckHandler | same | `RFC_RC RfcInstallAuthorizationCheckHandler(RFC_ON_AUTHORIZATION_CHECK, RFC_ERROR_INFO*)` | `RFC_RC RfcInstallAuthorizationCheckHandler(RFC_ON_AUTHORIZATION_CHECK, RFC_ERROR_INFO*)` |
| **RfcInstallBgRfcHandlers** | qualifier-only (ABI compatible) | `RFC_RC RfcInstallBgRfcHandlers(const SAP_UC*, RFC_ON_CHECK_UNIT, RFC_ON_COMMIT_UNIT, RFC_ON_ROLLBACK_UNIT, RFC_ON_CONFIRM_UNIT, RFC_ON_GET_UNIT_STATE, RFC_ERROR_INFO*)` | `RFC_RC RfcInstallBgRfcHandlers(SAP_UC const*, RFC_ON_CHECK_UNIT, RFC_ON_COMMIT_UNIT, RFC_ON_ROLLBACK_UNIT, RFC_ON_CONFIRM_UNIT, RFC_ON_GET_UNIT_STATE, RFC_ERROR_INFO*)` |
| RfcInstallGenericServerFunction | same | `RFC_RC RfcInstallGenericServerFunction(RFC_SERVER_FUNCTION, RFC_FUNC_DESC_CALLBACK, RFC_ERROR_INFO*)` | `RFC_RC RfcInstallGenericServerFunction(RFC_SERVER_FUNCTION, RFC_FUNC_DESC_CALLBACK, RFC_ERROR_INFO*)` |
| **RfcInstallTransactionHandlers** | qualifier-only (ABI compatible) | `RFC_RC RfcInstallTransactionHandlers(const SAP_UC*, RFC_ON_CHECK_TRANSACTION, RFC_ON_COMMIT_TRANSACTION, RFC_ON_ROLLBACK_TRANSACTION, RFC_ON_CONFIRM_TRANSACTION, RFC_ERROR_INFO*)` | `RFC_RC RfcInstallTransactionHandlers(SAP_UC const*, RFC_ON_CHECK_TRANSACTION, RFC_ON_COMMIT_TRANSACTION, RFC_ON_ROLLBACK_TRANSACTION, RFC_ON_CONFIRM_TRANSACTION, RFC_ERROR_INFO*)` |
| RfcInvoke | same | `RFC_RC RfcInvoke(RFC_CONNECTION_HANDLE, RFC_FUNCTION_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcInvoke(RFC_CONNECTION_HANDLE, RFC_FUNCTION_HANDLE, RFC_ERROR_INFO*)` |
| RfcInvokeInTransaction | same | `RFC_RC RfcInvokeInTransaction(RFC_TRANSACTION_HANDLE, RFC_FUNCTION_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcInvokeInTransaction(RFC_TRANSACTION_HANDLE, RFC_FUNCTION_HANDLE, RFC_ERROR_INFO*)` |
| RfcInvokeInUnit | same | `RFC_RC RfcInvokeInUnit(RFC_UNIT_HANDLE, RFC_FUNCTION_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcInvokeInUnit(RFC_UNIT_HANDLE, RFC_FUNCTION_HANDLE, RFC_ERROR_INFO*)` |
| **RfcIsConnectionHandleValid** | qualifier-only (ABI compatible) | `RFC_RC RfcIsConnectionHandleValid(RFC_CONNECTION_HANDLE, RFC_INT*, RFC_ERROR_INFO*)` | `RFC_RC RfcIsConnectionHandleValid(RFC_CONNECTION_HANDLE, int*, RFC_ERROR_INFO*)` |
| RfcLanguageIsoToSap | same | `RFC_RC RfcLanguageIsoToSap(const SAP_UC*, SAP_UC*, RFC_ERROR_INFO*)` | `RFC_RC RfcLanguageIsoToSap(const SAP_UC*, SAP_UC*, RFC_ERROR_INFO*)` |
| RfcLanguageSapToIso | same | `RFC_RC RfcLanguageSapToIso(const SAP_UC*, SAP_UC*, RFC_ERROR_INFO*)` | `RFC_RC RfcLanguageSapToIso(const SAP_UC*, SAP_UC*, RFC_ERROR_INFO*)` |
| RfcLaunchServer | same | `RFC_RC RfcLaunchServer(RFC_SERVER_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcLaunchServer(RFC_SERVER_HANDLE, RFC_ERROR_INFO*)` |
| RfcListenAndDispatch | same | `RFC_RC RfcListenAndDispatch(RFC_CONNECTION_HANDLE, int, RFC_ERROR_INFO*)` | `RFC_RC RfcListenAndDispatch(RFC_CONNECTION_HANDLE, int, RFC_ERROR_INFO*)` |
| **RfcLoadCryptoLibrary** | qualifier-only (ABI compatible) | `RFC_RC RfcLoadCryptoLibrary(const SAP_UC*, RFC_ERROR_INFO*)` | `RFC_RC RfcLoadCryptoLibrary(const SAP_UC*const, RFC_ERROR_INFO*)` |
| RfcMetadataBatchQuery | same | `RFC_RC RfcMetadataBatchQuery(RFC_CONNECTION_HANDLE, const SAP_UC**, unsigned, const SAP_UC**, unsigned, const SAP_UC**, unsigned, RFC_METADATA_QUERY_RESULT_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcMetadataBatchQuery(RFC_CONNECTION_HANDLE, const SAP_UC**, unsigned, const SAP_UC**, unsigned, const SAP_UC**, unsigned, RFC_METADATA_QUERY_RESULT_HANDLE, RFC_ERROR_INFO*)` |
| RfcMoveTo | same | `RFC_RC RfcMoveTo(RFC_TABLE_HANDLE, unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcMoveTo(RFC_TABLE_HANDLE, unsigned, RFC_ERROR_INFO*)` |
| **RfcOpenConnection** | qualifier-only (ABI compatible) | `RFC_CONNECTION_HANDLE RfcOpenConnection(RFC_CONNECTION_PARAMETER*, unsigned, RFC_ERROR_INFO*)` | `RFC_CONNECTION_HANDLE RfcOpenConnection(RFC_CONNECTION_PARAMETER const*, unsigned, RFC_ERROR_INFO*)` |
| RfcPing | same | `RFC_RC RfcPing(RFC_CONNECTION_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcPing(RFC_CONNECTION_HANDLE, RFC_ERROR_INFO*)` |
| RfcReloadIniFile | same | `RFC_RC RfcReloadIniFile(RFC_ERROR_INFO*)` | `RFC_RC RfcReloadIniFile(RFC_ERROR_INFO*)` |
| **RfcRemoveFunctionDesc** | qualifier-only (ABI compatible) | `RFC_RC RfcRemoveFunctionDesc(const SAP_UC*, const SAP_UC*, RFC_ERROR_INFO*)` | `RFC_RC RfcRemoveFunctionDesc(SAP_UC const*, SAP_UC const*, RFC_ERROR_INFO*)` |
| RfcRemoveThroughputFromConnection | same | `RFC_RC RfcRemoveThroughputFromConnection(RFC_CONNECTION_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcRemoveThroughputFromConnection(RFC_CONNECTION_HANDLE, RFC_ERROR_INFO*)` |
| **RfcRemoveTypeDesc** | qualifier-only (ABI compatible) | `RFC_RC RfcRemoveTypeDesc(SAP_UC*, SAP_UC*, RFC_ERROR_INFO*)` | `RFC_RC RfcRemoveTypeDesc(SAP_UC const*, SAP_UC const*, RFC_ERROR_INFO*)` |
| RfcReserveCapacity | same | `RFC_RC RfcReserveCapacity(RFC_TABLE_HANDLE, unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcReserveCapacity(RFC_TABLE_HANDLE, unsigned, RFC_ERROR_INFO*)` |
| RfcResetServerContext | same | `RFC_RC RfcResetServerContext(RFC_CONNECTION_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcResetServerContext(RFC_CONNECTION_HANDLE, RFC_ERROR_INFO*)` |
| RfcResetThroughput | same | `RFC_RC RfcResetThroughput(RFC_THROUGHPUT_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcResetThroughput(RFC_THROUGHPUT_HANDLE, RFC_ERROR_INFO*)` |
| RfcSAPUCToUTF8 | same | `RFC_RC RfcSAPUCToUTF8(const SAP_UC*, unsigned, RFC_BYTE*, unsigned*, unsigned*, RFC_ERROR_INFO*)` | `RFC_RC RfcSAPUCToUTF8(const SAP_UC*, unsigned, RFC_BYTE*, unsigned*, unsigned*, RFC_ERROR_INFO*)` |
| **RfcSetBytes** | qualifier-only (ABI compatible) | `RFC_RC RfcSetBytes(DATA_CONTAINER_HANDLE, SAP_UC*, SAP_RAW*, unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcSetBytes(DATA_CONTAINER_HANDLE, SAP_UC const*, const SAP_RAW*, unsigned, RFC_ERROR_INFO*)` |
| **RfcSetChars** | qualifier-only (ABI compatible) | `RFC_RC RfcSetChars(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_CHAR*, unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcSetChars(DATA_CONTAINER_HANDLE, SAP_UC const*, const RFC_CHAR*, unsigned, RFC_ERROR_INFO*)` |
| **RfcSetClientCipherSuites** | qualifier-only (ABI compatible) | `RFC_RC RfcSetClientCipherSuites(const SAP_UC*, RFC_ERROR_INFO*)` | `RFC_RC RfcSetClientCipherSuites(const SAP_UC*const, RFC_ERROR_INFO*)` |
| RfcSetCpicKeepalive | same | `RFC_RC RfcSetCpicKeepalive(unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcSetCpicKeepalive(unsigned, RFC_ERROR_INFO*)` |
| RfcSetCpicPongTimeout | same | `RFC_RC RfcSetCpicPongTimeout(unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcSetCpicPongTimeout(unsigned, RFC_ERROR_INFO*)` |
| **RfcSetDate** | qualifier-only (ABI compatible) | `RFC_RC RfcSetDate(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_DATE, RFC_ERROR_INFO*)` | `RFC_RC RfcSetDate(DATA_CONTAINER_HANDLE, SAP_UC const*, const RFC_DATE, RFC_ERROR_INFO*)` |
| **RfcSetFloat** | qualifier-only (ABI compatible) | `RFC_RC RfcSetFloat(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_FLOAT, RFC_ERROR_INFO*)` | `RFC_RC RfcSetFloat(DATA_CONTAINER_HANDLE, SAP_UC const*, const RFC_FLOAT, RFC_ERROR_INFO*)` |
| RfcSetGlobalLogonTimeout | same | `RFC_RC RfcSetGlobalLogonTimeout(unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcSetGlobalLogonTimeout(unsigned, RFC_ERROR_INFO*)` |
| RfcSetIniPath | same | `RFC_RC RfcSetIniPath(const SAP_UC*, RFC_ERROR_INFO*)` | `RFC_RC RfcSetIniPath(const SAP_UC*, RFC_ERROR_INFO*)` |
| **RfcSetInt** | qualifier-only (ABI compatible) | `RFC_RC RfcSetInt(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_INT, RFC_ERROR_INFO*)` | `RFC_RC RfcSetInt(DATA_CONTAINER_HANDLE, SAP_UC const*, const RFC_INT, RFC_ERROR_INFO*)` |
| **RfcSetInt8** | qualifier-only (ABI compatible) | `RFC_RC RfcSetInt8(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_INT8, RFC_ERROR_INFO*)` | `RFC_RC RfcSetInt8(DATA_CONTAINER_HANDLE, SAP_UC const*, const RFC_INT8, RFC_ERROR_INFO*)` |
| RfcSetMessageServerResponseTimeout | same | `RFC_RC RfcSetMessageServerResponseTimeout(unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcSetMessageServerResponseTimeout(unsigned, RFC_ERROR_INFO*)` |
| **RfcSetNum** | qualifier-only (ABI compatible) | `RFC_RC RfcSetNum(DATA_CONTAINER_HANDLE, SAP_UC*, SAP_UC*, unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcSetNum(DATA_CONTAINER_HANDLE, SAP_UC const*, const RFC_NUM*, unsigned, RFC_ERROR_INFO*)` |
| **RfcSetParameterActive** | qualifier-only (ABI compatible) | `RFC_RC RfcSetParameterActive(RFC_FUNCTION_HANDLE, SAP_UC*, int, RFC_ERROR_INFO*)` | `RFC_RC RfcSetParameterActive(RFC_FUNCTION_HANDLE, SAP_UC const*, int, RFC_ERROR_INFO*)` |
| **RfcSetServerCipherSuites** | qualifier-only (ABI compatible) | `RFC_RC RfcSetServerCipherSuites(const SAP_UC*, RFC_ERROR_INFO*)` | `RFC_RC RfcSetServerCipherSuites(const SAP_UC*const, RFC_ERROR_INFO*)` |
| RfcSetSocketTraceLevel | same | `RFC_RC RfcSetSocketTraceLevel(unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcSetSocketTraceLevel(unsigned, RFC_ERROR_INFO*)` |
| **RfcSetString** | qualifier-only (ABI compatible) | `RFC_RC RfcSetString(DATA_CONTAINER_HANDLE, SAP_UC*, SAP_UC*, unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcSetString(DATA_CONTAINER_HANDLE, SAP_UC const*, const SAP_UC*, unsigned, RFC_ERROR_INFO*)` |
| RfcSetThroughputOnConnection | same | `RFC_RC RfcSetThroughputOnConnection(RFC_CONNECTION_HANDLE, RFC_THROUGHPUT_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcSetThroughputOnConnection(RFC_CONNECTION_HANDLE, RFC_THROUGHPUT_HANDLE, RFC_ERROR_INFO*)` |
| **RfcSetTime** | qualifier-only (ABI compatible) | `RFC_RC RfcSetTime(DATA_CONTAINER_HANDLE, SAP_UC*, RFC_TIME, RFC_ERROR_INFO*)` | `RFC_RC RfcSetTime(DATA_CONTAINER_HANDLE, SAP_UC const*, const RFC_TIME, RFC_ERROR_INFO*)` |
| RfcSetTypeLength | same | `RFC_RC RfcSetTypeLength(RFC_TYPE_DESC_HANDLE, unsigned, unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcSetTypeLength(RFC_TYPE_DESC_HANDLE, unsigned, unsigned, RFC_ERROR_INFO*)` |
| RfcSetWebsocketPingInterval | same | `RFC_RC RfcSetWebsocketPingInterval(unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcSetWebsocketPingInterval(unsigned, RFC_ERROR_INFO*)` |
| RfcSetWebsocketPongTimeout | same | `RFC_RC RfcSetWebsocketPongTimeout(unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcSetWebsocketPongTimeout(unsigned, RFC_ERROR_INFO*)` |
| **RfcSetXString** | qualifier-only (ABI compatible) | `RFC_RC RfcSetXString(DATA_CONTAINER_HANDLE, SAP_UC*, SAP_RAW*, unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcSetXString(DATA_CONTAINER_HANDLE, SAP_UC const*, const SAP_RAW*, unsigned, RFC_ERROR_INFO*)` |
| RfcShutdownServer | same | `RFC_RC RfcShutdownServer(RFC_SERVER_HANDLE, unsigned, RFC_ERROR_INFO*)` | `RFC_RC RfcShutdownServer(RFC_SERVER_HANDLE, unsigned, RFC_ERROR_INFO*)` |
| RfcSubmitTransaction | same | `RFC_RC RfcSubmitTransaction(RFC_TRANSACTION_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcSubmitTransaction(RFC_TRANSACTION_HANDLE, RFC_ERROR_INFO*)` |
| RfcSubmitUnit | same | `RFC_RC RfcSubmitUnit(RFC_UNIT_HANDLE, RFC_ERROR_INFO*)` | `RFC_RC RfcSubmitUnit(RFC_UNIT_HANDLE, RFC_ERROR_INFO*)` |
| **RfcUTF8ToSAPUC** | qualifier-only (ABI compatible) | `RFC_RC RfcUTF8ToSAPUC(const unsigned char*, unsigned, SAP_UC*, unsigned*, unsigned*, RFC_ERROR_INFO*)` | `RFC_RC RfcUTF8ToSAPUC(const RFC_BYTE*, unsigned, SAP_UC*, unsigned*, unsigned*, RFC_ERROR_INFO*)` |

## Structs

| Struct | Status | Added in PL20 | Removed | Type/len changes |
| --- | --- | --- | --- | --- |
| RFC_ATTRIBUTES | same | - | - | - |
| RFC_CONNECTION_PARAMETER | same | - | - | - |
| RFC_ERROR_INFO | same | - | - | - |
| RFC_FIELD_DESC | same | - | - | - |
| RFC_PARAMETER_DESC | same | - | - | - |
| RFC_SECURITY_ATTRIBUTES | same | - | - | - |
| RFC_SERVER_ATTRIBUTES | same | - | - | - |
| RFC_SERVER_CONTEXT | same | - | - | - |
| RFC_UNIT_ATTRIBUTES | same | - | - | - |
| RFC_UNIT_IDENTIFIER | same | - | - | - |

## Enums

| Enum | Status | Added in PL20 | Removed |
| --- | --- | --- | --- |
| RFCTYPE | COMPATIBLE (additive) | _RFCTYPE_max_value | - |
| RFC_CALL_TYPE | same | - | - |
| RFC_DIRECTION | same | - | - |
| RFC_ERROR_GROUP | same | - | - |
| RFC_PROTOCOL_TYPE | same | - | - |
| RFC_RC | COMPATIBLE (additive) | _RFC_RC_max_value | - |
| RFC_SERVER_STATE | same | - | - |
| RFC_UNIT_STATE | same | - | - |

## PL20 symbols PyRFC does not bind (152)

Not a problem - informational only.

`RfcAddClassAttribute`, `RfcAddClassDesc`, `RfcAddException`, `RfcAddFunctionDesc`, `RfcAddImplementedInterface`, `RfcAddParentClass`, `RfcAddServerErrorListener`, `RfcAddServerSessionChangedListener`, `RfcAddServerStateChangedListener`, `RfcAddTypeDesc`, `RfcAppendRow`, `RfcCleanup`, `RfcClearRepository`, `RfcCloneStructure`, `RfcConfirmTransactionID`, `RfcCreateAbapObject`, `RfcCreateClassDesc`, `RfcCreateMetadataQueryResult`, `RfcCreateStructure`, `RfcCreateTable`, `RfcDeleteAllRows`, `RfcDescribeAbapObject`, `RfcDescribeMetadataQueryResult`, `RfcDescribeType`, `RfcDestroyAbapObject`, `RfcDestroyClassDesc`, `RfcDestroyMetadataQueryResult`, `RfcDestroyServerConnectionMonitorData`, `RfcDestroyStructure`, `RfcDestroyTable`, `RfcEnableAbapClassException`, `RfcEnableBASXML`, `RfcFreeSaplogonEntries`, `RfcFreeSaplogonEntry`, `RfcGetAbapClassException`, `RfcGetAbapObject`, `RfcGetAbapObjectByIndex`, `RfcGetAuthenticationAssertionTicket`, `RfcGetAuthenticationCertificateData`, `RfcGetAuthenticationPassword`, `RfcGetAuthenticationType`, `RfcGetAuthenticationUser`, `RfcGetBytesByIndex`, `RfcGetCachedClassDesc`, `RfcGetCachedTypeDesc`, `RfcGetCharsByIndex`, `RfcGetClassAttributeDescByIndex`, `RfcGetClassAttributeDescByName`, `RfcGetClassAttributesCount`, `RfcGetClassDesc`, `RfcGetClassName`, `RfcGetCurrentRow`, `RfcGetDateByIndex`, `RfcGetDecF16`, `RfcGetDecF16ByIndex`, `RfcGetDecF34`, `RfcGetDecF34ByIndex`, `RfcGetExceptionCount`, `RfcGetExceptionDescByIndex`, `RfcGetExceptionDescByName`, `RfcGetFloatByIndex`, `RfcGetImplementedInterfaceByIndex`, `RfcGetImplementedInterfacesCount`, `RfcGetInt1ByIndex`, `RfcGetInt2ByIndex`, `RfcGetInt8ByIndex`, `RfcGetIntByIndex`, `RfcGetLocalAddress`, `RfcGetMaximumCpicConversations`, `RfcGetMetadataQueryFailedEntry`, `RfcGetMetadataQuerySucceededEntry`, `RfcGetNumByIndex`, `RfcGetParentClassByIndex`, `RfcGetParentClassesCount`, `RfcGetPartnerExternalIP`, `RfcGetPartnerSNCKey`, `RfcGetPartnerSNCName`, `RfcGetPartnerSSOTicket`, `RfcGetRowType`, `RfcGetSapRouter`, `RfcGetSaplogonEntries`, `RfcGetSaplogonEntry`, `RfcGetServerConnectionMonitorData`, `RfcGetSessionEventAsString`, `RfcGetStringByIndex`, `RfcGetStringLengthByIndex`, `RfcGetStructureIntoCharBuffer`, `RfcGetThroughputFromServer`, `RfcGetTimeByIndex`, `RfcGetVersionInternal`, `RfcGetXStringByIndex`, `RfcInit`, `RfcInsertNewRow`, `RfcInsertRow`, `RfcInstallAuthenticationCheckHandler`, `RfcInstallPassportManager`, `RfcInstallPasswordChangeHandler`, `RfcInstallServerFunction`, `RfcIsAbapClassExceptionEnabled`, `RfcIsBASXMLSupported`, `RfcIsParameterActive`, `RfcLoadRepository`, `RfcMoveToFirstRow`, `RfcMoveToLastRow`, `RfcMoveToNextRow`, `RfcMoveToPreviousRow`, `RfcRegisterServer`, `RfcRemoveClassDesc`, `RfcRemoveThroughputFromServer`, `RfcSAPUCToUTF8_CCE`, `RfcSNCKeyToName`, `RfcSNCNameToKey`, `RfcSaveRepository`, `RfcSetAbapClassException`, `RfcSetAbapObject`, `RfcSetAbapObjectByIndex`, `RfcSetBytesByIndex`, `RfcSetCharsByIndex`, `RfcSetCpicTraceLevel`, `RfcSetDateByIndex`, `RfcSetDecF16`, `RfcSetDecF16ByIndex`, `RfcSetDecF34`, `RfcSetDecF34ByIndex`, `RfcSetFloatByIndex`, `RfcSetInt1`, `RfcSetInt1ByIndex`, `RfcSetInt2`, `RfcSetInt2ByIndex`, `RfcSetInt8ByIndex`, `RfcSetIntByIndex`, `RfcSetMaximumCpicConversations`, `RfcSetMaximumStoredTraceFiles`, `RfcSetMaximumTraceFileSize`, `RfcSetNumByIndex`, `RfcSetServerStateful`, `RfcSetStringByIndex`, `RfcSetStructure`, `RfcSetStructureByIndex`, `RfcSetStructureFromCharBuffer`, `RfcSetTable`, `RfcSetTableByIndex`, `RfcSetThroughputOnServer`, `RfcSetTimeByIndex`, `RfcSetTraceComponents`, `RfcSetTraceDir`, `RfcSetTraceEncoding`, `RfcSetTraceLevel`, `RfcSetTraceType`, `RfcSetXStringByIndex`, `RfcStartServer`, `RfcUTF8ToSAPUC_CCE`
