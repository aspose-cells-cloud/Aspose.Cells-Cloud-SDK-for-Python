# coding: utf-8
"""
<copyright company="Aspose" file="Floor.py">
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
from .area import Area


class Floor(Area):
    """
    Encapsulates the object that represents the floor of a 3-D chart.
    """

    swagger_types = {
        "border": "Line",
        "background_color": "Color",
        "fill_format": "FillFormat",
        "foreground_color": "Color",
        "format": "str",
        "invert_if_negative": "bool",
        "transparency": "float",
    }

    attribute_map = {
        "border": "Border",
        "background_color": "BackgroundColor",
        "fill_format": "FillFormat",
        "foreground_color": "ForegroundColor",
        "format": "Format",
        "invert_if_negative": "InvertIfNegative",
        "transparency": "Transparency",
    }

    @staticmethod
    def get_swagger_types():
        return Floor.swagger_types

    @staticmethod
    def get_attribute_map():
        return Floor.attribute_map

    def __init__(
        self,
        border=None,
        background_color=None,
        fill_format=None,
        foreground_color=None,
        format=None,
        invert_if_negative=None,
        transparency=None,
        **kw
    ):
        """
        Floor - a model defined in Swagger
        """
        self.container = {}
        self.container["border"] = None
        self.container["background_color"] = None
        self.container["fill_format"] = None
        self.container["foreground_color"] = None
        self.container["format"] = None
        self.container["invert_if_negative"] = None
        self.container["transparency"] = None
        params = locals()
        self.border = border
        if "border" in params:
            self.border = params["border"]

        self.background_color = background_color
        if "background_color" in params:
            self.background_color = params["background_color"]

        self.fill_format = fill_format
        if "fill_format" in params:
            self.fill_format = params["fill_format"]

        self.foreground_color = foreground_color
        if "foreground_color" in params:
            self.foreground_color = params["foreground_color"]

        self.format = format
        if "format" in params:
            self.format = params["format"]

        self.invert_if_negative = invert_if_negative
        if "invert_if_negative" in params:
            self.invert_if_negative = params["invert_if_negative"]

        self.transparency = transparency
        if "transparency" in params:
            self.transparency = params["transparency"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
