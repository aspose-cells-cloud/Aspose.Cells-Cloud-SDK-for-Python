# coding: utf-8
"""
<copyright company="Aspose" file="PageBreakOperateParameter.py">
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


class PageBreakOperateParameter(OperateParameter):
    """
    Represents page break operate parameter.
    """

    swagger_types = {
        "page_break_type": "str",
        "index": "int",
        "row": "int",
        "column": "int",
        "start_index": "int",
        "end_index": "int",
        "operate_type": "str",
    }

    attribute_map = {
        "page_break_type": "PageBreakType",
        "index": "Index",
        "row": "Row",
        "column": "Column",
        "start_index": "StartIndex",
        "end_index": "EndIndex",
        "operate_type": "OperateType",
    }

    @staticmethod
    def get_swagger_types():
        return PageBreakOperateParameter.swagger_types

    @staticmethod
    def get_attribute_map():
        return PageBreakOperateParameter.attribute_map

    def __init__(
        self,
        page_break_type=None,
        index=None,
        row=None,
        column=None,
        start_index=None,
        end_index=None,
        operate_type=None,
        **kw
    ):
        """
        PageBreakOperateParameter - a model defined in Swagger
        """
        self.container = {}
        self.container["page_break_type"] = None
        self.container["index"] = None
        self.container["row"] = None
        self.container["column"] = None
        self.container["start_index"] = None
        self.container["end_index"] = None
        self.container["operate_type"] = None
        params = locals()
        self.page_break_type = page_break_type
        if "page_break_type" in params:
            self.page_break_type = params["page_break_type"]

        self.index = index
        if "index" in params:
            self.index = params["index"]

        self.row = row
        if "row" in params:
            self.row = params["row"]

        self.column = column
        if "column" in params:
            self.column = params["column"]

        self.start_index = start_index
        if "start_index" in params:
            self.start_index = params["start_index"]

        self.end_index = end_index
        if "end_index" in params:
            self.end_index = params["end_index"]

        self.operate_type = operate_type
        if "operate_type" in params:
            self.operate_type = params["operate_type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
