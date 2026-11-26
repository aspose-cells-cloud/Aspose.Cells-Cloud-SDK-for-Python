# coding: utf-8
"""
<copyright company="Aspose" file="Column.py">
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


class Column(LinkElement):
    """
    Represents a single column in a worksheet.
    """

    swagger_types = {
        "group_level": "int",
        "index": "int",
        "is_hidden": "bool",
        "width": "float",
        "style": "LinkElement",
        "link": "Link",
    }

    attribute_map = {
        "group_level": "GroupLevel",
        "index": "Index",
        "is_hidden": "IsHidden",
        "width": "Width",
        "style": "Style",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return Column.swagger_types

    @staticmethod
    def get_attribute_map():
        return Column.attribute_map

    def __init__(
        self,
        group_level=None,
        index=None,
        is_hidden=None,
        width=None,
        style=None,
        link=None,
        **kw
    ):
        """
        Column - a model defined in Swagger
        """
        self.container = {}
        self.container["group_level"] = None
        self.container["index"] = None
        self.container["is_hidden"] = None
        self.container["width"] = None
        self.container["style"] = None
        self.container["link"] = None
        params = locals()
        self.group_level = group_level
        if "group_level" in params:
            self.group_level = params["group_level"]

        self.index = index
        if "index" in params:
            self.index = params["index"]

        self.is_hidden = is_hidden
        if "is_hidden" in params:
            self.is_hidden = params["is_hidden"]

        self.width = width
        if "width" in params:
            self.width = params["width"]

        self.style = style
        if "style" in params:
            self.style = params["style"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
