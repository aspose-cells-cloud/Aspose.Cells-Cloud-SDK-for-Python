# coding: utf-8
"""
<copyright company="Aspose" file="LegendEntry.py">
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


class LegendEntry(LinkElement):
    """
    Represents a legend entry in a chart legend.
    """

    swagger_types = {
        "auto_scale_font": "bool",
        "background_mode": "str",
        "font": "Font",
        "is_deleted": "bool",
        "link": "Link",
    }

    attribute_map = {
        "auto_scale_font": "AutoScaleFont",
        "background_mode": "BackgroundMode",
        "font": "Font",
        "is_deleted": "IsDeleted",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return LegendEntry.swagger_types

    @staticmethod
    def get_attribute_map():
        return LegendEntry.attribute_map

    def __init__(
        self,
        auto_scale_font=None,
        background_mode=None,
        font=None,
        is_deleted=None,
        link=None,
        **kw
    ):
        """
        LegendEntry - a model defined in Swagger
        """
        self.container = {}
        self.container["auto_scale_font"] = None
        self.container["background_mode"] = None
        self.container["font"] = None
        self.container["is_deleted"] = None
        self.container["link"] = None
        params = locals()
        self.auto_scale_font = auto_scale_font
        if "auto_scale_font" in params:
            self.auto_scale_font = params["auto_scale_font"]

        self.background_mode = background_mode
        if "background_mode" in params:
            self.background_mode = params["background_mode"]

        self.font = font
        if "font" in params:
            self.font = params["font"]

        self.is_deleted = is_deleted
        if "is_deleted" in params:
            self.is_deleted = params["is_deleted"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
