# coding: utf-8
"""
<copyright company="Aspose" file="Row.py">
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


class Row(LinkElement):
    """
    Represents a single row in a worksheet.
    """

    swagger_types = {
        "group_level": "int",
        "height": "float",
        "index": "int",
        "is_blank": "bool",
        "is_height_matched": "bool",
        "is_hidden": "bool",
        "style": "LinkElement",
        "link": "Link",
    }

    attribute_map = {
        "group_level": "GroupLevel",
        "height": "Height",
        "index": "Index",
        "is_blank": "IsBlank",
        "is_height_matched": "IsHeightMatched",
        "is_hidden": "IsHidden",
        "style": "Style",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return Row.swagger_types

    @staticmethod
    def get_attribute_map():
        return Row.attribute_map

    def __init__(
        self,
        group_level=None,
        height=None,
        index=None,
        is_blank=None,
        is_height_matched=None,
        is_hidden=None,
        style=None,
        link=None,
        **kw
    ):
        """
        Row - a model defined in Swagger
        """
        self.container = {}
        self.container["group_level"] = None
        self.container["height"] = None
        self.container["index"] = None
        self.container["is_blank"] = None
        self.container["is_height_matched"] = None
        self.container["is_hidden"] = None
        self.container["style"] = None
        self.container["link"] = None
        params = locals()
        self.group_level = group_level
        if "group_level" in params:
            self.group_level = params["group_level"]

        self.height = height
        if "height" in params:
            self.height = params["height"]

        self.index = index
        if "index" in params:
            self.index = params["index"]

        self.is_blank = is_blank
        if "is_blank" in params:
            self.is_blank = params["is_blank"]

        self.is_height_matched = is_height_matched
        if "is_height_matched" in params:
            self.is_height_matched = params["is_height_matched"]

        self.is_hidden = is_hidden
        if "is_hidden" in params:
            self.is_hidden = params["is_hidden"]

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
