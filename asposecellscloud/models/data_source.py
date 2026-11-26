# coding: utf-8
"""
<copyright company="Aspose" file="DataSource.py">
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


class DataSource(object):
    """
    Represents data source.
    """

    swagger_types = {
        "data_source_type": "str",
        "data_path": "str",
    }

    attribute_map = {
        "data_source_type": "DataSourceType",
        "data_path": "DataPath",
    }

    @staticmethod
    def get_swagger_types():
        return DataSource.swagger_types

    @staticmethod
    def get_attribute_map():
        return DataSource.attribute_map

    def __init__(self, data_source_type=None, data_path=None, **kw):
        """
        DataSource - a model defined in Swagger
        """
        self.container = {}
        self.container["data_source_type"] = None
        self.container["data_path"] = None
        params = locals()
        self.data_source_type = data_source_type
        if "data_source_type" in params:
            self.data_source_type = params["data_source_type"]

        self.data_path = data_path
        if "data_path" in params:
            self.data_path = params["data_path"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
