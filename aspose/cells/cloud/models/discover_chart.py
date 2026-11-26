# coding: utf-8
"""
<copyright company="Aspose" file="DiscoverChart.py">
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


class DiscoverChart(object):
    """
    Represents a chart, which is a chart created based on data analysis of a table.
    """

    swagger_types = {
        "name": "str",
        "sheet_name": "str",
        "title": "str",
        "type": "str",
        "data_range": "str",
        "thumbnail": "str",
    }

    attribute_map = {
        "name": "Name",
        "sheet_name": "SheetName",
        "title": "Title",
        "type": "Type",
        "data_range": "DataRange",
        "thumbnail": "Thumbnail",
    }

    @staticmethod
    def get_swagger_types():
        return DiscoverChart.swagger_types

    @staticmethod
    def get_attribute_map():
        return DiscoverChart.attribute_map

    def __init__(
        self,
        name=None,
        sheet_name=None,
        title=None,
        type=None,
        data_range=None,
        thumbnail=None,
        **kw
    ):
        """
        DiscoverChart - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["sheet_name"] = None
        self.container["title"] = None
        self.container["type"] = None
        self.container["data_range"] = None
        self.container["thumbnail"] = None
        params = locals()
        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.sheet_name = sheet_name
        if "sheet_name" in params:
            self.sheet_name = params["sheet_name"]

        self.title = title
        if "title" in params:
            self.title = params["title"]

        self.type = type
        if "type" in params:
            self.type = params["type"]

        self.data_range = data_range
        if "data_range" in params:
            self.data_range = params["data_range"]

        self.thumbnail = thumbnail
        if "thumbnail" in params:
            self.thumbnail = params["thumbnail"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
