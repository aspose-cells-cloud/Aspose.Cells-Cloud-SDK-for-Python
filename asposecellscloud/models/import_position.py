# coding: utf-8
"""
<copyright company="Aspose" file="ImportPosition.py">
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


class ImportPosition(object):
    """
    I can help with that. Just provide me with the features you'd like me to summarize.
    """

    swagger_types = {
        "sheet_name": "str",
        "row_index": "int",
        "column_index": "int",
    }

    attribute_map = {
        "sheet_name": "SheetName",
        "row_index": "RowIndex",
        "column_index": "ColumnIndex",
    }

    @staticmethod
    def get_swagger_types():
        return ImportPosition.swagger_types

    @staticmethod
    def get_attribute_map():
        return ImportPosition.attribute_map

    def __init__(self, sheet_name=None, row_index=None, column_index=None, **kw):
        """
        ImportPosition - a model defined in Swagger
        """
        self.container = {}
        self.container["sheet_name"] = None
        self.container["row_index"] = None
        self.container["column_index"] = None
        params = locals()
        self.sheet_name = sheet_name
        if "sheet_name" in params:
            self.sheet_name = params["sheet_name"]

        self.row_index = row_index
        if "row_index" in params:
            self.row_index = params["row_index"]

        self.column_index = column_index
        if "column_index" in params:
            self.column_index = params["column_index"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
