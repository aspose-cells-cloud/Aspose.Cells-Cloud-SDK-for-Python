# coding: utf-8
"""
<copyright company="Aspose" file="UnpivotColumn.py">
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
from .applied_operate import AppliedOperate


class UnpivotColumn(AppliedOperate):
    """
    Unpivot column.
    """

    swagger_types = {
        "unpivot_column_names": "list[str]",
        "column_map_name": "str",
        "value_map_name": "str",
        "applied_operate_type": "str",
    }

    attribute_map = {
        "unpivot_column_names": "UnpivotColumnNames",
        "column_map_name": "ColumnMapName",
        "value_map_name": "ValueMapName",
        "applied_operate_type": "AppliedOperateType",
    }

    @staticmethod
    def get_swagger_types():
        return UnpivotColumn.swagger_types

    @staticmethod
    def get_attribute_map():
        return UnpivotColumn.attribute_map

    def __init__(
        self,
        unpivot_column_names=None,
        column_map_name=None,
        value_map_name=None,
        applied_operate_type=None,
        **kw
    ):
        """
        UnpivotColumn - a model defined in Swagger
        """
        self.container = {}
        self.container["unpivot_column_names"] = None
        self.container["column_map_name"] = None
        self.container["value_map_name"] = None
        self.container["applied_operate_type"] = None
        params = locals()
        self.unpivot_column_names = unpivot_column_names
        if "unpivot_column_names" in params:
            self.unpivot_column_names = params["unpivot_column_names"]

        self.column_map_name = column_map_name
        if "column_map_name" in params:
            self.column_map_name = params["column_map_name"]

        self.value_map_name = value_map_name
        if "value_map_name" in params:
            self.value_map_name = params["value_map_name"]

        self.applied_operate_type = applied_operate_type
        if "applied_operate_type" in params:
            self.applied_operate_type = params["applied_operate_type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
