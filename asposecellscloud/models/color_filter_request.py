# coding: utf-8
"""
<copyright company="Aspose" file="ColorFilterRequest.py">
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


class ColorFilterRequest(object):
    """
    Indicates color filter request
    """

    swagger_types = {
        "pattern": "str",
        "foreground_color": "CellsColor",
        "background_color": "CellsColor",
    }

    attribute_map = {
        "pattern": "Pattern",
        "foreground_color": "ForegroundColor",
        "background_color": "BackgroundColor",
    }

    @staticmethod
    def get_swagger_types():
        return ColorFilterRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return ColorFilterRequest.attribute_map

    def __init__(
        self, pattern=None, foreground_color=None, background_color=None, **kw
    ):
        """
        ColorFilterRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["pattern"] = None
        self.container["foreground_color"] = None
        self.container["background_color"] = None
        params = locals()
        self.pattern = pattern
        if "pattern" in params:
            self.pattern = params["pattern"]

        self.foreground_color = foreground_color
        if "foreground_color" in params:
            self.foreground_color = params["foreground_color"]

        self.background_color = background_color
        if "background_color" in params:
            self.background_color = params["background_color"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
