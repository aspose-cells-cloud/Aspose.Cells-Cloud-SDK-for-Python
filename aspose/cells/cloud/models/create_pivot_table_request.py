# coding: utf-8
"""
<copyright company="Aspose" file="CreatePivotTableRequest.py">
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


class CreatePivotTableRequest(object):
    """
    Indicates create pivot table request
    """

    swagger_types = {
        "name": "str",
        "source_data": "str",
        "dest_cell_name": "str",
        "use_same_source": "bool",
        "pivot_field_rows": "list[int]",
        "pivot_field_columns": "list[int]",
        "pivot_field_data": "list[int]",
    }

    attribute_map = {
        "name": "Name",
        "source_data": "SourceData",
        "dest_cell_name": "DestCellName",
        "use_same_source": "UseSameSource",
        "pivot_field_rows": "PivotFieldRows",
        "pivot_field_columns": "PivotFieldColumns",
        "pivot_field_data": "PivotFieldData",
    }

    @staticmethod
    def get_swagger_types():
        return CreatePivotTableRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return CreatePivotTableRequest.attribute_map

    def __init__(
        self,
        name=None,
        source_data=None,
        dest_cell_name=None,
        use_same_source=None,
        pivot_field_rows=None,
        pivot_field_columns=None,
        pivot_field_data=None,
        **kw
    ):
        """
        CreatePivotTableRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["source_data"] = None
        self.container["dest_cell_name"] = None
        self.container["use_same_source"] = None
        self.container["pivot_field_rows"] = None
        self.container["pivot_field_columns"] = None
        self.container["pivot_field_data"] = None
        params = locals()
        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.source_data = source_data
        if "source_data" in params:
            self.source_data = params["source_data"]

        self.dest_cell_name = dest_cell_name
        if "dest_cell_name" in params:
            self.dest_cell_name = params["dest_cell_name"]

        self.use_same_source = use_same_source
        if "use_same_source" in params:
            self.use_same_source = params["use_same_source"]

        self.pivot_field_rows = pivot_field_rows
        if "pivot_field_rows" in params:
            self.pivot_field_rows = params["pivot_field_rows"]

        self.pivot_field_columns = pivot_field_columns
        if "pivot_field_columns" in params:
            self.pivot_field_columns = params["pivot_field_columns"]

        self.pivot_field_data = pivot_field_data
        if "pivot_field_data" in params:
            self.pivot_field_data = params["pivot_field_data"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
