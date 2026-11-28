/*
 * Minimal stub of sapucrfc.h (the SAP Unicode typedef header).
 * See the provenance note in sapnwrfc.h.
 */
#ifndef PYRFC_STUB_SAPUCRFC_H
#define PYRFC_STUB_SAPUCRFC_H

#include <stddef.h>

typedef unsigned short SAP_UC;      /* UTF-16 code unit */
typedef unsigned short SAP_CHAR;
typedef unsigned short SAP_USHORT;
typedef unsigned short SAP_UTF16;
typedef unsigned long long SAP_ULLONG;
typedef unsigned char SAP_RAW;

typedef SAP_RAW RFC_BYTE;
typedef SAP_UC  RFC_CHAR;
typedef RFC_CHAR RFC_NUM;
typedef SAP_RAW  RFC_INT1;
typedef short    RFC_INT2;
typedef int      RFC_INT;
typedef long long RFC_INT8;
typedef double   RFC_FLOAT;
typedef RFC_CHAR RFC_DATE[8];
typedef RFC_CHAR RFC_TIME[6];
typedef RFC_CHAR RFC_ABAP_NAME[30 + 1];
typedef RFC_CHAR RFC_PARAMETER_DEFVALUE[30 + 1];
typedef RFC_CHAR RFC_PARAMETER_TEXT[79 + 1];

#define RFC_TID_LN 24
typedef SAP_UC RFC_TID[RFC_TID_LN + 1];
#define RFC_UNITID_LN 32
typedef SAP_UC RFC_UNITID[RFC_UNITID_LN + 1];

/* Unicode helpers exported by the SDK's sapucum library. */
size_t strlenU(const SAP_UC *s);
SAP_UC *mallocU(size_t n);
void strncpyU(SAP_UC *dst, const SAP_UC *src, size_t n);
void memsetR(void *p, unsigned short c, size_t n);

#endif /* PYRFC_STUB_SAPUCRFC_H */
