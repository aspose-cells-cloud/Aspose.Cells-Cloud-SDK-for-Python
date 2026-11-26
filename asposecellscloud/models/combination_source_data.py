# coding: utf-8
"""
<copyright company="Aspose" file="CombinationSourceData.py">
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


class CombinationSourceData(object):
    """ """

    swagger_types = {
        "tag": "str",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "worksheet": "str",
        "table_name": "str",
        "cell_area": "str",
        "has_header": "bool",
    }

    attribute_map = {
        "tag": "Tag",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "worksheet": "Worksheet",
        "table_name": "TableName",
        "cell_area": "CellArea",
        "has_header": "HasHeader",
    }

    @staticmethod
    def get_swagger_types():
        return CombinationSourceData.swagger_types

    @staticmethod
    def get_attribute_map():
        return CombinationSourceData.attribute_map

    def __init__(
        self,
        tag=None,
        data_source=None,
        file_info=None,
        worksheet=None,
        table_name=None,
        cell_area=None,
        has_header=None,
        **kw
    ):
        """
        CombinationSourceData - a model defined in Swagger
        """
        self.container = {}
        self.container["tag"] = None
        self.container["data_source"] = None
        self.container["file_info"] = None
        self.container["worksheet"] = None
        self.container["table_name"] = None
        self.container["cell_area"] = None
        self.container["has_header"] = None
        params = locals()
        self.tag = tag
        if "tag" in params:
            self.tag = params["tag"]

        self.data_source = data_source
        if "data_source" in params:
            self.data_source = params["data_source"]

        self.file_info = file_info
        if "file_info" in params:
            self.file_info = params["file_info"]

        self.worksheet = worksheet
        if "worksheet" in params:
            self.worksheet = params["worksheet"]

        self.table_name = table_name
        if "table_name" in params:
            self.table_name = params["table_name"]

        self.cell_area = cell_area
        if "cell_area" in params:
            self.cell_area = params["cell_area"]

        self.has_header = has_header
        if "has_header" in params:
            self.has_header = params["has_header"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
