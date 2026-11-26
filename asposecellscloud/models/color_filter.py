# coding: utf-8
"""
<copyright company="Aspose" file="ColorFilter.py">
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


class ColorFilter(object):
    """
    Color filter.
    """

    swagger_types = {
        "filter_by_fill_color": "bool",
        "pattern": "str",
        "color": "CellsColor",
        "foreground_color_color": "CellsColor",
        "background_color": "CellsColor",
    }

    attribute_map = {
        "filter_by_fill_color": "FilterByFillColor",
        "pattern": "Pattern",
        "color": "Color",
        "foreground_color_color": "ForegroundColorColor",
        "background_color": "BackgroundColor",
    }

    @staticmethod
    def get_swagger_types():
        return ColorFilter.swagger_types

    @staticmethod
    def get_attribute_map():
        return ColorFilter.attribute_map

    def __init__(
        self,
        filter_by_fill_color=None,
        pattern=None,
        color=None,
        foreground_color_color=None,
        background_color=None,
        **kw
    ):
        """
        ColorFilter - a model defined in Swagger
        """
        self.container = {}
        self.container["filter_by_fill_color"] = None
        self.container["pattern"] = None
        self.container["color"] = None
        self.container["foreground_color_color"] = None
        self.container["background_color"] = None
        params = locals()
        self.filter_by_fill_color = filter_by_fill_color
        if "filter_by_fill_color" in params:
            self.filter_by_fill_color = params["filter_by_fill_color"]

        self.pattern = pattern
        if "pattern" in params:
            self.pattern = params["pattern"]

        self.color = color
        if "color" in params:
            self.color = params["color"]

        self.foreground_color_color = foreground_color_color
        if "foreground_color_color" in params:
            self.foreground_color_color = params["foreground_color_color"]

        self.background_color = background_color
        if "background_color" in params:
            self.background_color = params["background_color"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
