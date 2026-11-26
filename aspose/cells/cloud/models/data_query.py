# coding: utf-8
"""
<copyright company="Aspose" file="DataQuery.py">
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


class DataQuery(object):
    """
    Data query.
    """

    swagger_types = {
        "name": "str",
        "data_source_data_type": "str",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "data_item": "DataItem",
    }

    attribute_map = {
        "name": "Name",
        "data_source_data_type": "DataSourceDataType",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "data_item": "DataItem",
    }

    @staticmethod
    def get_swagger_types():
        return DataQuery.swagger_types

    @staticmethod
    def get_attribute_map():
        return DataQuery.attribute_map

    def __init__(
        self,
        name=None,
        data_source_data_type=None,
        data_source=None,
        file_info=None,
        data_item=None,
        **kw
    ):
        """
        DataQuery - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["data_source_data_type"] = None
        self.container["data_source"] = None
        self.container["file_info"] = None
        self.container["data_item"] = None
        params = locals()
        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.data_source_data_type = data_source_data_type
        if "data_source_data_type" in params:
            self.data_source_data_type = params["data_source_data_type"]

        self.data_source = data_source
        if "data_source" in params:
            self.data_source = params["data_source"]

        self.file_info = file_info
        if "file_info" in params:
            self.file_info = params["file_info"]

        self.data_item = data_item
        if "data_item" in params:
            self.data_item = params["data_item"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
