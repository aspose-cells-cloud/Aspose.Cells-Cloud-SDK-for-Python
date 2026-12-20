# coding: utf-8
"""
<copyright company="Aspose" file="Range.py">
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


class Range(object):
    """
    Encapsulates the object that represents a range of cells within a spreadsheet.
    """

    swagger_types = {
        "column_count": "int",
        "column_width": "float",
        "first_column": "int",
        "first_row": "int",
        "name": "str",
        "refers_to": "str",
        "row_count": "int",
        "row_height": "float",
        "worksheet": "str",
    }

    attribute_map = {
        "column_count": "ColumnCount",
        "column_width": "ColumnWidth",
        "first_column": "FirstColumn",
        "first_row": "FirstRow",
        "name": "Name",
        "refers_to": "RefersTo",
        "row_count": "RowCount",
        "row_height": "RowHeight",
        "worksheet": "Worksheet",
    }

    @staticmethod
    def get_swagger_types():
        return Range.swagger_types

    @staticmethod
    def get_attribute_map():
        return Range.attribute_map

    def __init__(
        self,
        column_count=None,
        column_width=None,
        first_column=None,
        first_row=None,
        name=None,
        refers_to=None,
        row_count=None,
        row_height=None,
        worksheet=None,
        **kw
    ):
        """
        Range - a model defined in Swagger
        """
        self.container = {}
        self.container["column_count"] = None
        self.container["column_width"] = None
        self.container["first_column"] = None
        self.container["first_row"] = None
        self.container["name"] = None
        self.container["refers_to"] = None
        self.container["row_count"] = None
        self.container["row_height"] = None
        self.container["worksheet"] = None
        params = locals()
        self.column_count = column_count
        if "column_count" in params:
            self.column_count = params["column_count"]

        self.column_width = column_width
        if "column_width" in params:
            self.column_width = params["column_width"]

        self.first_column = first_column
        if "first_column" in params:
            self.first_column = params["first_column"]

        self.first_row = first_row
        if "first_row" in params:
            self.first_row = params["first_row"]

        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.refers_to = refers_to
        if "refers_to" in params:
            self.refers_to = params["refers_to"]

        self.row_count = row_count
        if "row_count" in params:
            self.row_count = params["row_count"]

        self.row_height = row_height
        if "row_height" in params:
            self.row_height = params["row_height"]

        self.worksheet = worksheet
        if "worksheet" in params:
            self.worksheet = params["worksheet"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
