# coding: utf-8
"""
<copyright company="Aspose" file="NegativeBarFormat.py">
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


class NegativeBarFormat(object):
    """
    Represents the color settings of the data bars for negative values that are    defined by a
    data bar conditional formating rule.
    """

    swagger_types = {
        "border_color": "Color",
        "border_color_type": "str",
        "color": "Color",
        "color_type": "str",
    }

    attribute_map = {
        "border_color": "BorderColor",
        "border_color_type": "BorderColorType",
        "color": "Color",
        "color_type": "ColorType",
    }

    @staticmethod
    def get_swagger_types():
        return NegativeBarFormat.swagger_types

    @staticmethod
    def get_attribute_map():
        return NegativeBarFormat.attribute_map

    def __init__(
        self,
        border_color=None,
        border_color_type=None,
        color=None,
        color_type=None,
        **kw
    ):
        """
        NegativeBarFormat - a model defined in Swagger
        """
        self.container = {}
        self.container["border_color"] = None
        self.container["border_color_type"] = None
        self.container["color"] = None
        self.container["color_type"] = None
        params = locals()
        self.border_color = border_color
        if "border_color" in params:
            self.border_color = params["border_color"]

        self.border_color_type = border_color_type
        if "border_color_type" in params:
            self.border_color_type = params["border_color_type"]

        self.color = color
        if "color" in params:
            self.color = params["color"]

        self.color_type = color_type
        if "color_type" in params:
            self.color_type = params["color_type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
