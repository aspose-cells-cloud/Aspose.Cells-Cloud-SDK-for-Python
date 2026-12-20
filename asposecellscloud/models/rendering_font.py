# coding: utf-8
"""
<copyright company="Aspose" file="RenderingFont.py">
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


class RenderingFont(object):
    """
    Font for rendering.
    """

    swagger_types = {
        "name": "str",
        "size": "float",
        "bold": "bool",
        "italic": "bool",
        "color": "Color",
    }

    attribute_map = {
        "name": "Name",
        "size": "Size",
        "bold": "Bold",
        "italic": "Italic",
        "color": "Color",
    }

    @staticmethod
    def get_swagger_types():
        return RenderingFont.swagger_types

    @staticmethod
    def get_attribute_map():
        return RenderingFont.attribute_map

    def __init__(self, name=None, size=None, bold=None, italic=None, color=None, **kw):
        """
        RenderingFont - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["size"] = None
        self.container["bold"] = None
        self.container["italic"] = None
        self.container["color"] = None
        params = locals()
        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.size = size
        if "size" in params:
            self.size = params["size"]

        self.bold = bold
        if "bold" in params:
            self.bold = params["bold"]

        self.italic = italic
        if "italic" in params:
            self.italic = params["italic"]

        self.color = color
        if "color" in params:
            self.color = params["color"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
