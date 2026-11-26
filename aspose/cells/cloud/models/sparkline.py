# coding: utf-8
"""
<copyright company="Aspose" file="Sparkline.py">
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


class Sparkline(object):
    """
    A sparkline represents a tiny chart or graphic in a worksheet cell that provides a visual
    representation of data.
    """

    swagger_types = {
        "column": "int",
        "data_range": "str",
        "row": "int",
    }

    attribute_map = {
        "column": "Column",
        "data_range": "DataRange",
        "row": "Row",
    }

    @staticmethod
    def get_swagger_types():
        return Sparkline.swagger_types

    @staticmethod
    def get_attribute_map():
        return Sparkline.attribute_map

    def __init__(self, column=None, data_range=None, row=None, **kw):
        """
        Sparkline - a model defined in Swagger
        """
        self.container = {}
        self.container["column"] = None
        self.container["data_range"] = None
        self.container["row"] = None
        params = locals()
        self.column = column
        if "column" in params:
            self.column = params["column"]

        self.data_range = data_range
        if "data_range" in params:
            self.data_range = params["data_range"]

        self.row = row
        if "row" in params:
            self.row = params["row"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
