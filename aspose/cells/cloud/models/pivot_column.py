# coding: utf-8
"""
<copyright company="Aspose" file="PivotColumn.py">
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


class PivotColumn(AppliedOperate):
    """
    Represents pivot column for data table.
    """

    swagger_types = {
        "pivot_column_name": "str",
        "value_column_names": "list[str]",
        "applied_operate_type": "str",
    }

    attribute_map = {
        "pivot_column_name": "PivotColumnName",
        "value_column_names": "ValueColumnNames",
        "applied_operate_type": "AppliedOperateType",
    }

    @staticmethod
    def get_swagger_types():
        return PivotColumn.swagger_types

    @staticmethod
    def get_attribute_map():
        return PivotColumn.attribute_map

    def __init__(
        self,
        pivot_column_name=None,
        value_column_names=None,
        applied_operate_type=None,
        **kw
    ):
        """
        PivotColumn - a model defined in Swagger
        """
        self.container = {}
        self.container["pivot_column_name"] = None
        self.container["value_column_names"] = None
        self.container["applied_operate_type"] = None
        params = locals()
        self.pivot_column_name = pivot_column_name
        if "pivot_column_name" in params:
            self.pivot_column_name = params["pivot_column_name"]

        self.value_column_names = value_column_names
        if "value_column_names" in params:
            self.value_column_names = params["value_column_names"]

        self.applied_operate_type = applied_operate_type
        if "applied_operate_type" in params:
            self.applied_operate_type = params["applied_operate_type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
