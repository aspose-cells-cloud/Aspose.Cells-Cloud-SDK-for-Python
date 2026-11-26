# coding: utf-8
"""
<copyright company="Aspose" file="Border.py">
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


class Border(object):
    """
    Encapsulates the object that represents the cell border.
    """

    swagger_types = {
        "line_style": "str",
        "color": "Color",
        "border_type": "str",
        "theme_color": "ThemeColor",
        "argb_color": "int",
    }

    attribute_map = {
        "line_style": "LineStyle",
        "color": "Color",
        "border_type": "BorderType",
        "theme_color": "ThemeColor",
        "argb_color": "ArgbColor",
    }

    @staticmethod
    def get_swagger_types():
        return Border.swagger_types

    @staticmethod
    def get_attribute_map():
        return Border.attribute_map

    def __init__(
        self,
        line_style=None,
        color=None,
        border_type=None,
        theme_color=None,
        argb_color=None,
        **kw
    ):
        """
        Border - a model defined in Swagger
        """
        self.container = {}
        self.container["line_style"] = None
        self.container["color"] = None
        self.container["border_type"] = None
        self.container["theme_color"] = None
        self.container["argb_color"] = None
        params = locals()
        self.line_style = line_style
        if "line_style" in params:
            self.line_style = params["line_style"]

        self.color = color
        if "color" in params:
            self.color = params["color"]

        self.border_type = border_type
        if "border_type" in params:
            self.border_type = params["border_type"]

        self.theme_color = theme_color
        if "theme_color" in params:
            self.theme_color = params["theme_color"]

        self.argb_color = argb_color
        if "argb_color" in params:
            self.argb_color = params["argb_color"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
