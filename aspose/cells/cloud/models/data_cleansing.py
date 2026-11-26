# coding: utf-8
"""
<copyright company="Aspose" file="DataCleansing.py">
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


class DataCleansing(object):
    """
    Represents data cleansing.
    """

    swagger_types = {
        "ranges": "list[Range]",
        "need_fill_data": "bool",
        "data_fill": "DataFill",
    }

    attribute_map = {
        "ranges": "Ranges",
        "need_fill_data": "NeedFillData",
        "data_fill": "DataFill",
    }

    @staticmethod
    def get_swagger_types():
        return DataCleansing.swagger_types

    @staticmethod
    def get_attribute_map():
        return DataCleansing.attribute_map

    def __init__(self, ranges=None, need_fill_data=None, data_fill=None, **kw):
        """
        DataCleansing - a model defined in Swagger
        """
        self.container = {}
        self.container["ranges"] = None
        self.container["need_fill_data"] = None
        self.container["data_fill"] = None
        params = locals()
        self.ranges = ranges
        if "ranges" in params:
            self.ranges = params["ranges"]

        self.need_fill_data = need_fill_data
        if "need_fill_data" in params:
            self.need_fill_data = params["need_fill_data"]

        self.data_fill = data_fill
        if "data_fill" in params:
            self.data_fill = params["data_fill"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
