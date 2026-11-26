# coding: utf-8
"""
<copyright company="Aspose" file="Font.py">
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


class Font(object):
    """
    Encapsulates the font object used in a spreadsheet.
    """

    swagger_types = {
        "color": "Color",
        "double_size": "float",
        "is_bold": "bool",
        "is_italic": "bool",
        "is_strikeout": "bool",
        "is_subscript": "bool",
        "is_superscript": "bool",
        "name": "str",
        "size": "int",
        "underline": "str",
    }

    attribute_map = {
        "color": "Color",
        "double_size": "DoubleSize",
        "is_bold": "IsBold",
        "is_italic": "IsItalic",
        "is_strikeout": "IsStrikeout",
        "is_subscript": "IsSubscript",
        "is_superscript": "IsSuperscript",
        "name": "Name",
        "size": "Size",
        "underline": "Underline",
    }

    @staticmethod
    def get_swagger_types():
        return Font.swagger_types

    @staticmethod
    def get_attribute_map():
        return Font.attribute_map

    def __init__(
        self,
        color=None,
        double_size=None,
        is_bold=None,
        is_italic=None,
        is_strikeout=None,
        is_subscript=None,
        is_superscript=None,
        name=None,
        size=None,
        underline=None,
        **kw
    ):
        """
        Font - a model defined in Swagger
        """
        self.container = {}
        self.container["color"] = None
        self.container["double_size"] = None
        self.container["is_bold"] = None
        self.container["is_italic"] = None
        self.container["is_strikeout"] = None
        self.container["is_subscript"] = None
        self.container["is_superscript"] = None
        self.container["name"] = None
        self.container["size"] = None
        self.container["underline"] = None
        params = locals()
        self.color = color
        if "color" in params:
            self.color = params["color"]

        self.double_size = double_size
        if "double_size" in params:
            self.double_size = params["double_size"]

        self.is_bold = is_bold
        if "is_bold" in params:
            self.is_bold = params["is_bold"]

        self.is_italic = is_italic
        if "is_italic" in params:
            self.is_italic = params["is_italic"]

        self.is_strikeout = is_strikeout
        if "is_strikeout" in params:
            self.is_strikeout = params["is_strikeout"]

        self.is_subscript = is_subscript
        if "is_subscript" in params:
            self.is_subscript = params["is_subscript"]

        self.is_superscript = is_superscript
        if "is_superscript" in params:
            self.is_superscript = params["is_superscript"]

        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.size = size
        if "size" in params:
            self.size = params["size"]

        self.underline = underline
        if "underline" in params:
            self.underline = params["underline"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
