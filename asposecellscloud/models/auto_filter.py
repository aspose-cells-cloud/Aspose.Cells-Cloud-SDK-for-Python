# coding: utf-8
"""
<copyright company="Aspose" file="AutoFilter.py">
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


class AutoFilter(LinkElement):
    """
    Represents autofiltering for the specified worksheet.
    """

    swagger_types = {
        "filter_columns": "list[FilterColumn]",
        "range": "str",
        "sorter": "DataSorter",
        "show_filter_button": "bool",
        "link": "Link",
    }

    attribute_map = {
        "filter_columns": "FilterColumns",
        "range": "Range",
        "sorter": "Sorter",
        "show_filter_button": "ShowFilterButton",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return AutoFilter.swagger_types

    @staticmethod
    def get_attribute_map():
        return AutoFilter.attribute_map

    def __init__(
        self,
        filter_columns=None,
        range=None,
        sorter=None,
        show_filter_button=None,
        link=None,
        **kw
    ):
        """
        AutoFilter - a model defined in Swagger
        """
        self.container = {}
        self.container["filter_columns"] = None
        self.container["range"] = None
        self.container["sorter"] = None
        self.container["show_filter_button"] = None
        self.container["link"] = None
        params = locals()
        self.filter_columns = filter_columns
        if "filter_columns" in params:
            self.filter_columns = params["filter_columns"]

        self.range = range
        if "range" in params:
            self.range = params["range"]

        self.sorter = sorter
        if "sorter" in params:
            self.sorter = params["sorter"]

        self.show_filter_button = show_filter_button
        if "show_filter_button" in params:
            self.show_filter_button = params["show_filter_button"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
