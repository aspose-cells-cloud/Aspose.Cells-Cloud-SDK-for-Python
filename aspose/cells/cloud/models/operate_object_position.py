# coding: utf-8
"""
<copyright company="Aspose" file="OperateObjectPosition.py">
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


class OperateObjectPosition(object):
    """
    Represents operate object position.
    """

    swagger_types = {
        "data_source": "DataSource",
        "workbook": "FileSource",
        "sheet_name": "str",
        "chart_index": "int",
        "shape_index": "int",
        "cell_name": "str",
        "list_object_index": "int",
    }

    attribute_map = {
        "data_source": "DataSource",
        "workbook": "Workbook",
        "sheet_name": "SheetName",
        "chart_index": "ChartIndex",
        "shape_index": "ShapeIndex",
        "cell_name": "CellName",
        "list_object_index": "ListObjectIndex",
    }

    @staticmethod
    def get_swagger_types():
        return OperateObjectPosition.swagger_types

    @staticmethod
    def get_attribute_map():
        return OperateObjectPosition.attribute_map

    def __init__(
        self,
        data_source=None,
        workbook=None,
        sheet_name=None,
        chart_index=None,
        shape_index=None,
        cell_name=None,
        list_object_index=None,
        **kw
    ):
        """
        OperateObjectPosition - a model defined in Swagger
        """
        self.container = {}
        self.container["data_source"] = None
        self.container["workbook"] = None
        self.container["sheet_name"] = None
        self.container["chart_index"] = None
        self.container["shape_index"] = None
        self.container["cell_name"] = None
        self.container["list_object_index"] = None
        params = locals()
        self.data_source = data_source
        if "data_source" in params:
            self.data_source = params["data_source"]

        self.workbook = workbook
        if "workbook" in params:
            self.workbook = params["workbook"]

        self.sheet_name = sheet_name
        if "sheet_name" in params:
            self.sheet_name = params["sheet_name"]

        self.chart_index = chart_index
        if "chart_index" in params:
            self.chart_index = params["chart_index"]

        self.shape_index = shape_index
        if "shape_index" in params:
            self.shape_index = params["shape_index"]

        self.cell_name = cell_name
        if "cell_name" in params:
            self.cell_name = params["cell_name"]

        self.list_object_index = list_object_index
        if "list_object_index" in params:
            self.list_object_index = params["list_object_index"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
