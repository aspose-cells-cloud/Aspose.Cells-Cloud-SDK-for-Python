# coding: utf-8
"""
<copyright company="Aspose" file="DataFill.py">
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


class DataFill(object):
    """
    Represents data filling.
    """

    swagger_types = {
        "ranges": "list[Range]",
        "data_fill_default_value": "DataFillValue",
        "data_column_fill_value_list": "list[DataColumnFillValue]",
    }

    attribute_map = {
        "ranges": "Ranges",
        "data_fill_default_value": "DataFillDefaultValue",
        "data_column_fill_value_list": "DataColumnFillValueList",
    }

    @staticmethod
    def get_swagger_types():
        return DataFill.swagger_types

    @staticmethod
    def get_attribute_map():
        return DataFill.attribute_map

    def __init__(
        self,
        ranges=None,
        data_fill_default_value=None,
        data_column_fill_value_list=None,
        **kw
    ):
        """
        DataFill - a model defined in Swagger
        """
        self.container = {}
        self.container["ranges"] = None
        self.container["data_fill_default_value"] = None
        self.container["data_column_fill_value_list"] = None
        params = locals()
        self.ranges = ranges
        if "ranges" in params:
            self.ranges = params["ranges"]

        self.data_fill_default_value = data_fill_default_value
        if "data_fill_default_value" in params:
            self.data_fill_default_value = params["data_fill_default_value"]

        self.data_column_fill_value_list = data_column_fill_value_list
        if "data_column_fill_value_list" in params:
            self.data_column_fill_value_list = params["data_column_fill_value_list"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
