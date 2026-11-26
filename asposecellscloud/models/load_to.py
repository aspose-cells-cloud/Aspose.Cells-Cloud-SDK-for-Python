# coding: utf-8
"""
<copyright company="Aspose" file="LoadTo.py">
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


class LoadTo(object):
    """
    A description of the location to which the data is mounted.
    """

    swagger_types = {
        "worksheet": "str",
        "begin_row_index": "int",
        "begin_column_index": "int",
    }

    attribute_map = {
        "worksheet": "Worksheet",
        "begin_row_index": "beginRowIndex",
        "begin_column_index": "beginColumnIndex",
    }

    @staticmethod
    def get_swagger_types():
        return LoadTo.swagger_types

    @staticmethod
    def get_attribute_map():
        return LoadTo.attribute_map

    def __init__(
        self, worksheet=None, begin_row_index=None, begin_column_index=None, **kw
    ):
        """
        LoadTo - a model defined in Swagger
        """
        self.container = {}
        self.container["worksheet"] = None
        self.container["begin_row_index"] = None
        self.container["begin_column_index"] = None
        params = locals()
        self.worksheet = worksheet
        if "worksheet" in params:
            self.worksheet = params["worksheet"]

        self.begin_row_index = begin_row_index
        if "begin_row_index" in params:
            self.begin_row_index = params["begin_row_index"]

        self.begin_column_index = begin_column_index
        if "begin_column_index" in params:
            self.begin_column_index = params["begin_column_index"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
