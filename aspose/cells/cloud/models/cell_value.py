# coding: utf-8
"""
<copyright company="Aspose" file="CellValue.py">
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


class CellValue(object):
    """
    Represents the cell value and corresponding type.
    """

    swagger_types = {
        "row_index": "int",
        "column_index": "int",
        "type": "str",
        "value": "str",
        "formula": "str",
        "style": "Style",
    }

    attribute_map = {
        "row_index": "rowIndex",
        "column_index": "columnIndex",
        "type": "type",
        "value": "value",
        "formula": "formula",
        "style": "style",
    }

    @staticmethod
    def get_swagger_types():
        return CellValue.swagger_types

    @staticmethod
    def get_attribute_map():
        return CellValue.attribute_map

    def __init__(
        self,
        row_index=None,
        column_index=None,
        type=None,
        value=None,
        formula=None,
        style=None,
        **kw
    ):
        """
        CellValue - a model defined in Swagger
        """
        self.container = {}
        self.container["row_index"] = None
        self.container["column_index"] = None
        self.container["type"] = None
        self.container["value"] = None
        self.container["formula"] = None
        self.container["style"] = None
        params = locals()
        self.row_index = row_index
        if "row_index" in params:
            self.row_index = params["row_index"]

        self.column_index = column_index
        if "column_index" in params:
            self.column_index = params["column_index"]

        self.type = type
        if "type" in params:
            self.type = params["type"]

        self.value = value
        if "value" in params:
            self.value = params["value"]

        self.formula = formula
        if "formula" in params:
            self.formula = params["formula"]

        self.style = style
        if "style" in params:
            self.style = params["style"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
