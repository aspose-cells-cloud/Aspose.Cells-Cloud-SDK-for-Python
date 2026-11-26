# coding: utf-8
"""
<copyright company="Aspose" file="PivotTableOperateParameter.py">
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
from .operate_parameter import OperateParameter


class PivotTableOperateParameter(OperateParameter):
    """
    Represents pivot table operate parameter.
    """

    swagger_types = {
        "source_data": "str",
        "dest_cell_name": "str",
        "table_name": "str",
        "use_same_source": "bool",
        "pivot_table_index": "int",
        "pivot_field_rows": "list[int]",
        "pivot_field_columns": "list[int]",
        "pivot_field_data": "list[int]",
        "operate_type": "str",
    }

    attribute_map = {
        "source_data": "SourceData",
        "dest_cell_name": "DestCellName",
        "table_name": "TableName",
        "use_same_source": "UseSameSource",
        "pivot_table_index": "PivotTableIndex",
        "pivot_field_rows": "PivotFieldRows",
        "pivot_field_columns": "PivotFieldColumns",
        "pivot_field_data": "PivotFieldData",
        "operate_type": "OperateType",
    }

    @staticmethod
    def get_swagger_types():
        return PivotTableOperateParameter.swagger_types

    @staticmethod
    def get_attribute_map():
        return PivotTableOperateParameter.attribute_map

    def __init__(
        self,
        source_data=None,
        dest_cell_name=None,
        table_name=None,
        use_same_source=None,
        pivot_table_index=None,
        pivot_field_rows=None,
        pivot_field_columns=None,
        pivot_field_data=None,
        operate_type=None,
        **kw
    ):
        """
        PivotTableOperateParameter - a model defined in Swagger
        """
        self.container = {}
        self.container["source_data"] = None
        self.container["dest_cell_name"] = None
        self.container["table_name"] = None
        self.container["use_same_source"] = None
        self.container["pivot_table_index"] = None
        self.container["pivot_field_rows"] = None
        self.container["pivot_field_columns"] = None
        self.container["pivot_field_data"] = None
        self.container["operate_type"] = None
        params = locals()
        self.source_data = source_data
        if "source_data" in params:
            self.source_data = params["source_data"]

        self.dest_cell_name = dest_cell_name
        if "dest_cell_name" in params:
            self.dest_cell_name = params["dest_cell_name"]

        self.table_name = table_name
        if "table_name" in params:
            self.table_name = params["table_name"]

        self.use_same_source = use_same_source
        if "use_same_source" in params:
            self.use_same_source = params["use_same_source"]

        self.pivot_table_index = pivot_table_index
        if "pivot_table_index" in params:
            self.pivot_table_index = params["pivot_table_index"]

        self.pivot_field_rows = pivot_field_rows
        if "pivot_field_rows" in params:
            self.pivot_field_rows = params["pivot_field_rows"]

        self.pivot_field_columns = pivot_field_columns
        if "pivot_field_columns" in params:
            self.pivot_field_columns = params["pivot_field_columns"]

        self.pivot_field_data = pivot_field_data
        if "pivot_field_data" in params:
            self.pivot_field_data = params["pivot_field_data"]

        self.operate_type = operate_type
        if "operate_type" in params:
            self.operate_type = params["operate_type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
