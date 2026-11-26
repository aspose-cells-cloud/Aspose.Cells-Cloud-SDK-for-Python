# coding: utf-8
"""
<copyright company="Aspose" file="WorkbookEncryptionRequest.py">
  Copyright (c) 2026 Aspose.Cells Cloud
</copyright>
<summary>
 Permission is hereby granted, free of charge, to any person obtaining a copy
 of this software and associated documentation files (the "Software"), to deal
 in the Software without restriction, including without limitation the rights
 to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
 copies of the Software, and to permit persons to whom the Software is
 furnished to do so, subject to the following conditions:

 The above copyright notice and this permission notice shall be included in all
 copies or substantial portions of the Software.

 THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
 IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
 FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
 AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
 LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
 OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
 SOFTWARE.
</summary>
"""

from pprint import pformat


class WorkbookEncryptionRequest(object):
    """
    Used by workbook encryption/decryption requests.
    """

    swagger_types = {
        "encryption_type": "str",
        "key_length": "int",
        "password": "str",
    }

    attribute_map = {
        "encryption_type": "EncryptionType",
        "key_length": "KeyLength",
        "password": "Password",
    }

    @staticmethod
    def get_swagger_types():
        return WorkbookEncryptionRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return WorkbookEncryptionRequest.attribute_map

    def __init__(self, encryption_type=None, key_length=None, password=None, **kw):
        """
        WorkbookEncryptionRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["encryption_type"] = None
        self.container["key_length"] = None
        self.container["password"] = None
        params = locals()
        self.encryption_type = encryption_type
        if "encryption_type" in params:
            self.encryption_type = params["encryption_type"]

        self.key_length = key_length
        if "key_length" in params:
            self.key_length = params["key_length"]

        self.password = password
        if "password" in params:
            self.password = params["password"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
