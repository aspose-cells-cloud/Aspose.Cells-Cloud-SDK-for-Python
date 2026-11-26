# coding: utf-8
"""
<copyright company="Aspose" file="ProtectWorkbookRequest.py">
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


class ProtectWorkbookRequest(object):
    """
    Indicates protect workbook request
    """

    swagger_types = {
        "aways_open_read_only": "bool",
        "encrypt_with_password": "str",
        "protect_current_sheet": "Protection",
        "protect_all_sheets": "Protection",
        "protect_workbook_structure": "str",
        "digital_signature": "DigitalSignature",
        "mark_as_final": "bool",
    }

    attribute_map = {
        "aways_open_read_only": "AwaysOpenReadOnly",
        "encrypt_with_password": "EncryptWithPassword",
        "protect_current_sheet": "ProtectCurrentSheet",
        "protect_all_sheets": "ProtectAllSheets",
        "protect_workbook_structure": "ProtectWorkbookStructure",
        "digital_signature": "DigitalSignature",
        "mark_as_final": "MarkAsFinal",
    }

    @staticmethod
    def get_swagger_types():
        return ProtectWorkbookRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return ProtectWorkbookRequest.attribute_map

    def __init__(
        self,
        aways_open_read_only=None,
        encrypt_with_password=None,
        protect_current_sheet=None,
        protect_all_sheets=None,
        protect_workbook_structure=None,
        digital_signature=None,
        mark_as_final=None,
        **kw
    ):
        """
        ProtectWorkbookRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["aways_open_read_only"] = None
        self.container["encrypt_with_password"] = None
        self.container["protect_current_sheet"] = None
        self.container["protect_all_sheets"] = None
        self.container["protect_workbook_structure"] = None
        self.container["digital_signature"] = None
        self.container["mark_as_final"] = None
        params = locals()
        self.aways_open_read_only = aways_open_read_only
        if "aways_open_read_only" in params:
            self.aways_open_read_only = params["aways_open_read_only"]

        self.encrypt_with_password = encrypt_with_password
        if "encrypt_with_password" in params:
            self.encrypt_with_password = params["encrypt_with_password"]

        self.protect_current_sheet = protect_current_sheet
        if "protect_current_sheet" in params:
            self.protect_current_sheet = params["protect_current_sheet"]

        self.protect_all_sheets = protect_all_sheets
        if "protect_all_sheets" in params:
            self.protect_all_sheets = params["protect_all_sheets"]

        self.protect_workbook_structure = protect_workbook_structure
        if "protect_workbook_structure" in params:
            self.protect_workbook_structure = params["protect_workbook_structure"]

        self.digital_signature = digital_signature
        if "digital_signature" in params:
            self.digital_signature = params["digital_signature"]

        self.mark_as_final = mark_as_final
        if "mark_as_final" in params:
            self.mark_as_final = params["mark_as_final"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
