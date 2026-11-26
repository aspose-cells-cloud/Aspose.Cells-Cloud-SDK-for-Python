# coding: utf-8
"""
<copyright company="Aspose" file="ChartDataTable.py">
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


class ChartDataTable(LinkElement):
    """
    Represents a chart data table.
    """

    swagger_types = {
        "auto_scale_font": "bool",
        "background_mode": "str",
        "border": "Line",
        "font": "Font",
        "has_border_horizontal": "bool",
        "has_border_outline": "bool",
        "has_border_vertical": "bool",
        "show_legend_key": "bool",
        "link": "Link",
    }

    attribute_map = {
        "auto_scale_font": "AutoScaleFont",
        "background_mode": "BackgroundMode",
        "border": "Border",
        "font": "Font",
        "has_border_horizontal": "HasBorderHorizontal",
        "has_border_outline": "HasBorderOutline",
        "has_border_vertical": "HasBorderVertical",
        "show_legend_key": "ShowLegendKey",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return ChartDataTable.swagger_types

    @staticmethod
    def get_attribute_map():
        return ChartDataTable.attribute_map

    def __init__(
        self,
        auto_scale_font=None,
        background_mode=None,
        border=None,
        font=None,
        has_border_horizontal=None,
        has_border_outline=None,
        has_border_vertical=None,
        show_legend_key=None,
        link=None,
        **kw
    ):
        """
        ChartDataTable - a model defined in Swagger
        """
        self.container = {}
        self.container["auto_scale_font"] = None
        self.container["background_mode"] = None
        self.container["border"] = None
        self.container["font"] = None
        self.container["has_border_horizontal"] = None
        self.container["has_border_outline"] = None
        self.container["has_border_vertical"] = None
        self.container["show_legend_key"] = None
        self.container["link"] = None
        params = locals()
        self.auto_scale_font = auto_scale_font
        if "auto_scale_font" in params:
            self.auto_scale_font = params["auto_scale_font"]

        self.background_mode = background_mode
        if "background_mode" in params:
            self.background_mode = params["background_mode"]

        self.border = border
        if "border" in params:
            self.border = params["border"]

        self.font = font
        if "font" in params:
            self.font = params["font"]

        self.has_border_horizontal = has_border_horizontal
        if "has_border_horizontal" in params:
            self.has_border_horizontal = params["has_border_horizontal"]

        self.has_border_outline = has_border_outline
        if "has_border_outline" in params:
            self.has_border_outline = params["has_border_outline"]

        self.has_border_vertical = has_border_vertical
        if "has_border_vertical" in params:
            self.has_border_vertical = params["has_border_vertical"]

        self.show_legend_key = show_legend_key
        if "show_legend_key" in params:
            self.show_legend_key = params["show_legend_key"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
