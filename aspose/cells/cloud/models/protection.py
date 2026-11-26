# coding: utf-8
"""
<copyright company="Aspose" file="Protection.py">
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


class Protection(object):
    """
    Represents the various types of protection options available for a worksheet.
    """

    swagger_types = {
        "allow_deleting_column": "bool",
        "allow_deleting_row": "bool",
        "allow_filtering": "bool",
        "allow_formatting_cell": "bool",
        "allow_formatting_column": "bool",
        "allow_formatting_row": "bool",
        "allow_inserting_column": "bool",
        "allow_inserting_hyperlink": "bool",
        "allow_inserting_row": "bool",
        "allow_sorting": "bool",
        "allow_using_pivot_table": "bool",
        "allow_editing_content": "bool",
        "allow_editing_object": "bool",
        "allow_editing_scenario": "bool",
        "password": "str",
        "allow_selecting_locked_cell": "bool",
        "allow_selecting_unlocked_cell": "bool",
    }

    attribute_map = {
        "allow_deleting_column": "AllowDeletingColumn",
        "allow_deleting_row": "AllowDeletingRow",
        "allow_filtering": "AllowFiltering",
        "allow_formatting_cell": "AllowFormattingCell",
        "allow_formatting_column": "AllowFormattingColumn",
        "allow_formatting_row": "AllowFormattingRow",
        "allow_inserting_column": "AllowInsertingColumn",
        "allow_inserting_hyperlink": "AllowInsertingHyperlink",
        "allow_inserting_row": "AllowInsertingRow",
        "allow_sorting": "AllowSorting",
        "allow_using_pivot_table": "AllowUsingPivotTable",
        "allow_editing_content": "AllowEditingContent",
        "allow_editing_object": "AllowEditingObject",
        "allow_editing_scenario": "AllowEditingScenario",
        "password": "Password",
        "allow_selecting_locked_cell": "AllowSelectingLockedCell",
        "allow_selecting_unlocked_cell": "AllowSelectingUnlockedCell",
    }

    @staticmethod
    def get_swagger_types():
        return Protection.swagger_types

    @staticmethod
    def get_attribute_map():
        return Protection.attribute_map

    def __init__(
        self,
        allow_deleting_column=None,
        allow_deleting_row=None,
        allow_filtering=None,
        allow_formatting_cell=None,
        allow_formatting_column=None,
        allow_formatting_row=None,
        allow_inserting_column=None,
        allow_inserting_hyperlink=None,
        allow_inserting_row=None,
        allow_sorting=None,
        allow_using_pivot_table=None,
        allow_editing_content=None,
        allow_editing_object=None,
        allow_editing_scenario=None,
        password=None,
        allow_selecting_locked_cell=None,
        allow_selecting_unlocked_cell=None,
        **kw
    ):
        """
        Protection - a model defined in Swagger
        """
        self.container = {}
        self.container["allow_deleting_column"] = None
        self.container["allow_deleting_row"] = None
        self.container["allow_filtering"] = None
        self.container["allow_formatting_cell"] = None
        self.container["allow_formatting_column"] = None
        self.container["allow_formatting_row"] = None
        self.container["allow_inserting_column"] = None
        self.container["allow_inserting_hyperlink"] = None
        self.container["allow_inserting_row"] = None
        self.container["allow_sorting"] = None
        self.container["allow_using_pivot_table"] = None
        self.container["allow_editing_content"] = None
        self.container["allow_editing_object"] = None
        self.container["allow_editing_scenario"] = None
        self.container["password"] = None
        self.container["allow_selecting_locked_cell"] = None
        self.container["allow_selecting_unlocked_cell"] = None
        params = locals()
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

        self.allow_sorting = allow_sorting
        if "allow_sorting" in params:
            self.allow_sorting = params["allow_sorting"]

        self.allow_using_pivot_table = allow_using_pivot_table
        if "allow_using_pivot_table" in params:
            self.allow_using_pivot_table = params["allow_using_pivot_table"]

        self.allow_editing_content = allow_editing_content
        if "allow_editing_content" in params:
            self.allow_editing_content = params["allow_editing_content"]

        self.allow_editing_object = allow_editing_object
        if "allow_editing_object" in params:
            self.allow_editing_object = params["allow_editing_object"]

        self.allow_editing_scenario = allow_editing_scenario
        if "allow_editing_scenario" in params:
            self.allow_editing_scenario = params["allow_editing_scenario"]

        self.password = password
        if "password" in params:
            self.password = params["password"]

        self.allow_selecting_locked_cell = allow_selecting_locked_cell
        if "allow_selecting_locked_cell" in params:
            self.allow_selecting_locked_cell = params["allow_selecting_locked_cell"]

        self.allow_selecting_unlocked_cell = allow_selecting_unlocked_cell
        if "allow_selecting_unlocked_cell" in params:
            self.allow_selecting_unlocked_cell = params["allow_selecting_unlocked_cell"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
