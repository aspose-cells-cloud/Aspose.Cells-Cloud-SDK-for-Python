# coding: utf-8
"""
<copyright company="Aspose" file="PlotArea.py">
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
from .chart_frame import ChartFrame


class PlotArea(ChartFrame):
    """
    Encapsulates the object that represents the plot area in a chart.
    """

    swagger_types = {
        "inner_height": "int",
        "inner_width": "int",
        "inner_x": "int",
        "inner_y": "int",
        "area": "Area",
        "auto_scale_font": "bool",
        "background_mode": "str",
        "border": "Line",
        "font": "Font",
        "is_automatic_size": "bool",
        "is_inner_mode": "bool",
        "shadow": "bool",
        "width": "int",
        "height": "int",
        "x": "int",
        "y": "int",
    }

    attribute_map = {
        "inner_height": "InnerHeight",
        "inner_width": "InnerWidth",
        "inner_x": "InnerX",
        "inner_y": "InnerY",
        "area": "Area",
        "auto_scale_font": "AutoScaleFont",
        "background_mode": "BackgroundMode",
        "border": "Border",
        "font": "Font",
        "is_automatic_size": "IsAutomaticSize",
        "is_inner_mode": "IsInnerMode",
        "shadow": "Shadow",
        "width": "Width",
        "height": "Height",
        "x": "X",
        "y": "Y",
    }

    @staticmethod
    def get_swagger_types():
        return PlotArea.swagger_types

    @staticmethod
    def get_attribute_map():
        return PlotArea.attribute_map

    def __init__(
        self,
        inner_height=None,
        inner_width=None,
        inner_x=None,
        inner_y=None,
        area=None,
        auto_scale_font=None,
        background_mode=None,
        border=None,
        font=None,
        is_automatic_size=None,
        is_inner_mode=None,
        shadow=None,
        width=None,
        height=None,
        x=None,
        y=None,
        **kw
    ):
        """
        PlotArea - a model defined in Swagger
        """
        self.container = {}
        self.container["inner_height"] = None
        self.container["inner_width"] = None
        self.container["inner_x"] = None
        self.container["inner_y"] = None
        self.container["area"] = None
        self.container["auto_scale_font"] = None
        self.container["background_mode"] = None
        self.container["border"] = None
        self.container["font"] = None
        self.container["is_automatic_size"] = None
        self.container["is_inner_mode"] = None
        self.container["shadow"] = None
        self.container["width"] = None
        self.container["height"] = None
        self.container["x"] = None
        self.container["y"] = None
        params = locals()
        self.inner_height = inner_height
        if "inner_height" in params:
            self.inner_height = params["inner_height"]

        self.inner_width = inner_width
        if "inner_width" in params:
            self.inner_width = params["inner_width"]

        self.inner_x = inner_x
        if "inner_x" in params:
            self.inner_x = params["inner_x"]

        self.inner_y = inner_y
        if "inner_y" in params:
            self.inner_y = params["inner_y"]

        self.area = area
        if "area" in params:
            self.area = params["area"]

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

        self.is_automatic_size = is_automatic_size
        if "is_automatic_size" in params:
            self.is_automatic_size = params["is_automatic_size"]

        self.is_inner_mode = is_inner_mode
        if "is_inner_mode" in params:
            self.is_inner_mode = params["is_inner_mode"]

        self.shadow = shadow
        if "shadow" in params:
            self.shadow = params["shadow"]

        self.width = width
        if "width" in params:
            self.width = params["width"]

        self.height = height
        if "height" in params:
            self.height = params["height"]

        self.x = x
        if "x" in params:
            self.x = params["x"]

        self.y = y
        if "y" in params:
            self.y = params["y"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
