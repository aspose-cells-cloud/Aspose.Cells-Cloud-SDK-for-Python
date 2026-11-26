# coding: utf-8
"""
<copyright company="Aspose" file="Hyperlink.py">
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


class Hyperlink(LinkElement):
    """
    Encapsulates the object that represents a hyperlink.
    """

    swagger_types = {
        "address": "str",
        "area": "CellArea",
        "screen_tip": "str",
        "text_to_display": "str",
        "link_type": "str",
        "link": "Link",
    }

    attribute_map = {
        "address": "Address",
        "area": "Area",
        "screen_tip": "ScreenTip",
        "text_to_display": "TextToDisplay",
        "link_type": "LinkType",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return Hyperlink.swagger_types

    @staticmethod
    def get_attribute_map():
        return Hyperlink.attribute_map

    def __init__(
        self,
        address=None,
        area=None,
        screen_tip=None,
        text_to_display=None,
        link_type=None,
        link=None,
        **kw
    ):
        """
        Hyperlink - a model defined in Swagger
        """
        self.container = {}
        self.container["address"] = None
        self.container["area"] = None
        self.container["screen_tip"] = None
        self.container["text_to_display"] = None
        self.container["link_type"] = None
        self.container["link"] = None
        params = locals()
        self.address = address
        if "address" in params:
            self.address = params["address"]

        self.area = area
        if "area" in params:
            self.area = params["area"]

        self.screen_tip = screen_tip
        if "screen_tip" in params:
            self.screen_tip = params["screen_tip"]

        self.text_to_display = text_to_display
        if "text_to_display" in params:
            self.text_to_display = params["text_to_display"]

        self.link_type = link_type
        if "link_type" in params:
            self.link_type = params["link_type"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
