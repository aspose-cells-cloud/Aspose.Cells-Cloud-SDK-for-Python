# coding: utf-8
"""
<copyright company="Aspose" file="ProtectSheetParameter.py">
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


class ProtectSheetParameter(object):
    """
    Class Summary: The features discussed include natural language processing, image
    recognition, data visualization, clustering, regression, classification, and recommendation
    systems.
    """

    swagger_types = {
        "protection_type": "str",
        "password": "str",
        "allow_edit_area": "list[str]",
        "allow_deleting_column": "str",
        "allow_deleting_row": "str",
        "allow_filtering": "str",
        "allow_formatting_cell": "str",
        "allow_formatting_column": "str",
        "allow_formatting_row": "str",
        "allow_inserting_column": "str",
        "allow_inserting_hyperlink": "str",
        "allow_inserting_row": "str",
        "allow_selecting_locked_cell": "str",
        "allow_selecting_unlocked_cell": "str",
        "allow_sorting": "str",
        "allow_using_pivot_table": "str",
    }

    attribute_map = {
        "protection_type": "ProtectionType",
        "password": "Password",
        "allow_edit_area": "AllowEditArea",
        "allow_deleting_column": "AllowDeletingColumn",
        "allow_deleting_row": "AllowDeletingRow",
        "allow_filtering": "AllowFiltering",
        "allow_formatting_cell": "AllowFormattingCell",
        "allow_formatting_column": "AllowFormattingColumn",
        "allow_formatting_row": "AllowFormattingRow",
        "allow_inserting_column": "AllowInsertingColumn",
        "allow_inserting_hyperlink": "AllowInsertingHyperlink",
        "allow_inserting_row": "AllowInsertingRow",
        "allow_selecting_locked_cell": "AllowSelectingLockedCell",
        "allow_selecting_unlocked_cell": "AllowSelectingUnlockedCell",
        "allow_sorting": "AllowSorting",
        "allow_using_pivot_table": "AllowUsingPivotTable",
    }

    @staticmethod
    def get_swagger_types():
        return ProtectSheetParameter.swagger_types

    @staticmethod
    def get_attribute_map():
        return ProtectSheetParameter.attribute_map

    def __init__(
        self,
        protection_type=None,
        password=None,
        allow_edit_area=None,
        allow_deleting_column=None,
        allow_deleting_row=None,
        allow_filtering=None,
        allow_formatting_cell=None,
        allow_formatting_column=None,
        allow_formatting_row=None,
        allow_inserting_column=None,
        allow_inserting_hyperlink=None,
        allow_inserting_row=None,
        allow_selecting_locked_cell=None,
        allow_selecting_unlocked_cell=None,
        allow_sorting=None,
        allow_using_pivot_table=None,
        **kw
    ):
        """
        ProtectSheetParameter - a model defined in Swagger
        """
        self.container = {}
        self.container["protection_type"] = None
        self.container["password"] = None
        self.container["allow_edit_area"] = None
        self.container["allow_deleting_column"] = None
        self.container["allow_deleting_row"] = None
        self.container["allow_filtering"] = None
        self.container["allow_formatting_cell"] = None
        self.container["allow_formatting_column"] = None
        self.container["allow_formatting_row"] = None
        self.container["allow_inserting_column"] = None
        self.container["allow_inserting_hyperlink"] = None
        self.container["allow_inserting_row"] = None
        self.container["allow_selecting_locked_cell"] = None
        self.container["allow_selecting_unlocked_cell"] = None
        self.container["allow_sorting"] = None
        self.container["allow_using_pivot_table"] = None
        params = locals()
        self.protection_type = protection_type
        if "protection_type" in params:
            self.protection_type = params["protection_type"]

        self.password = password
        if "password" in params:
            self.password = params["password"]

        self.allow_edit_area = allow_edit_area
        if "allow_edit_area" in params:
            self.allow_edit_area = params["allow_edit_area"]

        self.allow_deleting_column = allow_deleting_column
        if "allow_deleting_column" in params:
            self.allow_deleting_column = params["allow_deleting_column"]

        self.allow_deleting_row = allow_deleting_row
        if "allow_deleting_row" in params:
            self.allow_deleting_row = params["allow_deleting_row"]

        self.allow_filtering = allow_filtering
        if "allow_filtering" in params:
            self.allow_filtering = params["allow_filtering"]

        self.allow_formatting_cell = allow_formatting_cell
        if "allow_formatting_cell" in params:
            self.allow_formatting_cell = params["allow_formatting_cell"]

        self.allow_formatting_column = allow_formatting_column
        if "allow_formatting_column" in params:
            self.allow_formatting_column = params["allow_formatting_column"]

        self.allow_formatting_row = allow_formatting_row
        if "allow_formatting_row" in params:
            self.allow_formatting_row = params["allow_formatting_row"]

        self.allow_inserting_column = allow_inserting_column
        if "allow_inserting_column" in params:
            self.allow_inserting_column = params["allow_inserting_column"]

        self.allow_inserting_hyperlink = allow_inserting_hyperlink
        if "allow_inserting_hyperlink" in params:
            self.allow_inserting_hyperlink = params["allow_inserting_hyperlink"]

        self.allow_inserting_row = allow_inserting_row
        if "allow_inserting_row" in params:
            self.allow_inserting_row = params["allow_inserting_row"]

        self.allow_selecting_locked_cell = allow_selecting_locked_cell
        if "allow_selecting_locked_cell" in params:
            self.allow_selecting_locked_cell = params["allow_selecting_locked_cell"]

        self.allow_selecting_unlocked_cell = allow_selecting_unlocked_cell
        if "allow_selecting_unlocked_cell" in params:
            self.allow_selecting_unlocked_cell = params["allow_selecting_unlocked_cell"]

        self.allow_sorting = allow_sorting
        if "allow_sorting" in params:
            self.allow_sorting = params["allow_sorting"]

        self.allow_using_pivot_table = allow_using_pivot_table
        if "allow_using_pivot_table" in params:
            self.allow_using_pivot_table = params["allow_using_pivot_table"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
