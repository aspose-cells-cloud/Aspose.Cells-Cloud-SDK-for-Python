# coding: utf-8
"""
<copyright company="Aspose" file="PicFormatOption.py">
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


class PicFormatOption(object):
    """
    Represents picture format option
    """

    swagger_types = {
        "type": "str",
        "scale": "float",
        "left": "float",
        "right": "float",
        "top": "float",
        "bottom": "float",
    }

    attribute_map = {
        "type": "Type",
        "scale": "Scale",
        "left": "Left",
        "right": "Right",
        "top": "Top",
        "bottom": "Bottom",
    }

    @staticmethod
    def get_swagger_types():
        return PicFormatOption.swagger_types

    @staticmethod
    def get_attribute_map():
        return PicFormatOption.attribute_map

    def __init__(
        self, type=None, scale=None, left=None, right=None, top=None, bottom=None, **kw
    ):
        """
        PicFormatOption - a model defined in Swagger
        """
        self.container = {}
        self.container["type"] = None
        self.container["scale"] = None
        self.container["left"] = None
        self.container["right"] = None
        self.container["top"] = None
        self.container["bottom"] = None
        params = locals()
        self.type = type
        if "type" in params:
            self.type = params["type"]

        self.scale = scale
        if "scale" in params:
            self.scale = params["scale"]

        self.left = left
        if "left" in params:
            self.left = params["left"]

        self.right = right
        if "right" in params:
            self.right = params["right"]

        self.top = top
        if "top" in params:
            self.top = params["top"]

        self.bottom = bottom
        if "bottom" in params:
            self.bottom = params["bottom"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
