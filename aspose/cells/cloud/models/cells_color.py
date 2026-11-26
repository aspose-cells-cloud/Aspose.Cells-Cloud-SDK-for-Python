# coding: utf-8
"""
<copyright company="Aspose" file="CellsColor.py">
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


class CellsColor(object):
    """
    Represents all types of color.
    """

    swagger_types = {
        "color": "Color",
        "color_index": "int",
        "is_shape_color": "bool",
        "tint": "float",
        "argb": "int",
        "theme_color": "ThemeColor",
        "type": "str",
        "transparency": "float",
    }

    attribute_map = {
        "color": "Color",
        "color_index": "ColorIndex",
        "is_shape_color": "IsShapeColor",
        "tint": "tint",
        "argb": "Argb",
        "theme_color": "ThemeColor",
        "type": "Type",
        "transparency": "Transparency",
    }

    @staticmethod
    def get_swagger_types():
        return CellsColor.swagger_types

    @staticmethod
    def get_attribute_map():
        return CellsColor.attribute_map

    def __init__(
        self,
        color=None,
        color_index=None,
        is_shape_color=None,
        tint=None,
        argb=None,
        theme_color=None,
        type=None,
        transparency=None,
        **kw
    ):
        """
        CellsColor - a model defined in Swagger
        """
        self.container = {}
        self.container["color"] = None
        self.container["color_index"] = None
        self.container["is_shape_color"] = None
        self.container["tint"] = None
        self.container["argb"] = None
        self.container["theme_color"] = None
        self.container["type"] = None
        self.container["transparency"] = None
        params = locals()
        self.color = color
        if "color" in params:
            self.color = params["color"]

        self.color_index = color_index
        if "color_index" in params:
            self.color_index = params["color_index"]

        self.is_shape_color = is_shape_color
        if "is_shape_color" in params:
            self.is_shape_color = params["is_shape_color"]

        self.tint = tint
        if "tint" in params:
            self.tint = params["tint"]

        self.argb = argb
        if "argb" in params:
            self.argb = params["argb"]

        self.theme_color = theme_color
        if "theme_color" in params:
            self.theme_color = params["theme_color"]

        self.type = type
        if "type" in params:
            self.type = params["type"]

        self.transparency = transparency
        if "transparency" in params:
            self.transparency = params["transparency"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
