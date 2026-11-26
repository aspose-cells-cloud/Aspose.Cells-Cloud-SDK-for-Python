# coding: utf-8
"""
<copyright company="Aspose" file="Rows.py">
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
from .link_element import LinkElement


class Rows(LinkElement):
    """
    Collects the  objects that represent the individual rows in a worksheet.
    """

    swagger_types = {
        "max_row": "int",
        "rows_count": "int",
        "rows_list": "list[LinkElement]",
        "link": "Link",
    }

    attribute_map = {
        "max_row": "MaxRow",
        "rows_count": "RowsCount",
        "rows_list": "RowsList",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return Rows.swagger_types

    @staticmethod
    def get_attribute_map():
        return Rows.attribute_map

    def __init__(self, max_row=None, rows_count=None, rows_list=None, link=None, **kw):
        """
        Rows - a model defined in Swagger
        """
        self.container = {}
        self.container["max_row"] = None
        self.container["rows_count"] = None
        self.container["rows_list"] = None
        self.container["link"] = None
        params = locals()
        self.max_row = max_row
        if "max_row" in params:
            self.max_row = params["max_row"]

        self.rows_count = rows_count
        if "rows_count" in params:
            self.rows_count = params["rows_count"]

        self.rows_list = rows_list
        if "rows_list" in params:
            self.rows_list = params["rows_list"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
