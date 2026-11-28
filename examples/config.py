# SPDX-FileCopyrightText: 2013 SAP SE Srdjan Boskovic <srdjan.boskovic@sap.com>
#
# SPDX-License-Identifier: Apache-2.0

import os

coevi51_params = {
    "ashost": os.environ.get("SAP_ASHOST", "sap.example.com"),
    "sysnr": os.environ.get("SAP_SYSNR", "00"),
    "client": os.environ.get("SAP_CLIENT", "001"),
    "user": os.environ.get("SAP_USER", "RFCUSER"),
    "passwd": os.environ.get("SAP_PASSWD", ""),
    "lang": os.environ.get("SAP_LANG", "EN"),
}


def get_error(ex):
    error = {}
    ex_type_full = str(type(ex))
    print(ex_type_full)
    error["code"] = ex.code if "code" in ex else "<None>"
    error["key"] = ex.key if "key" in ex else "<None>"
    error["message"] = ex.message.split("\n")
    error["msg_class"] = ex.msg_class if "msg_class" in ex else "<None>"
    error["msg_type"] = ex.msg_type if "msg_type" in ex else "<None>"
    error["msg_number"] = ex.msg_number if "msg_number" in ex else "<None>"
    error["msg_v1"] = ex.msg_v1 if "msg_v1" in ex else "<None>"
    return error
