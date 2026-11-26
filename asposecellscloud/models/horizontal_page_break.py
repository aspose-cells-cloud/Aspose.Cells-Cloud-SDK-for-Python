# coding: utf-8
"""
<copyright company="Aspose" file="HorizontalPageBreak.py">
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


class HorizontalPageBreak(object):
    """
    Encapsulates the object that represents a horizontal page break.
    """

    swagger_types = {
        "row": "int",
        "end_column": "int",
        "start_column": "int",
    }

    attribute_map = {
        "row": "Row",
        "end_column": "EndColumn",
        "start_column": "StartColumn",
    }

    @staticmethod
    def get_swagger_types():
        return HorizontalPageBreak.swagger_types

    @staticmethod
    def get_attribute_map():
        return HorizontalPageBreak.attribute_map

    def __init__(self, row=None, end_column=None, start_column=None, **kw):
        """
        HorizontalPageBreak - a model defined in Swagger
        """
        self.container = {}
        self.container["row"] = None
        self.container["end_column"] = None
        self.container["start_column"] = None
        params = locals()
        self.row = row
        if "row" in params:
            self.row = params["row"]

        self.end_column = end_column
        if "end_column" in params:
            self.end_column = params["end_column"]

        self.start_column = start_column
        if "start_column" in params:
            self.start_column = params["start_column"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
