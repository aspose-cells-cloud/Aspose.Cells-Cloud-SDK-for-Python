# coding: utf-8
"""
<copyright company="Aspose" file="ThemeColor.py">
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


class ThemeColor(object):
    """
    Represents a theme color.
    """

    swagger_types = {
        "color_type": "str",
        "tint": "float",
    }

    attribute_map = {
        "color_type": "ColorType",
        "tint": "Tint",
    }

    @staticmethod
    def get_swagger_types():
        return ThemeColor.swagger_types

    @staticmethod
    def get_attribute_map():
        return ThemeColor.attribute_map

    def __init__(self, color_type=None, tint=None, **kw):
        """
        ThemeColor - a model defined in Swagger
        """
        self.container = {}
        self.container["color_type"] = None
        self.container["tint"] = None
        params = locals()
        self.color_type = color_type
        if "color_type" in params:
            self.color_type = params["color_type"]

        self.tint = tint
        if "tint" in params:
            self.tint = params["tint"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
