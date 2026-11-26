# coding: utf-8
"""
<copyright company="Aspose" file="PatternFill.py">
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


class PatternFill(object):
    """
    Encapsulates the object that represents pattern fill format
    """

    swagger_types = {
        "pattern": "str",
        "background_cells_color": "CellsColor",
        "foreground_cells_color": "CellsColor",
        "foreground_color": "Color",
        "background_color": "Color",
        "back_transparency": "float",
        "fore_transparency": "float",
    }

    attribute_map = {
        "pattern": "Pattern",
        "background_cells_color": "BackgroundCellsColor",
        "foreground_cells_color": "ForegroundCellsColor",
        "foreground_color": "ForegroundColor",
        "background_color": "BackgroundColor",
        "back_transparency": "BackTransparency",
        "fore_transparency": "ForeTransparency",
    }

    @staticmethod
    def get_swagger_types():
        return PatternFill.swagger_types

    @staticmethod
    def get_attribute_map():
        return PatternFill.attribute_map

    def __init__(
        self,
        pattern=None,
        background_cells_color=None,
        foreground_cells_color=None,
        foreground_color=None,
        background_color=None,
        back_transparency=None,
        fore_transparency=None,
        **kw
    ):
        """
        PatternFill - a model defined in Swagger
        """
        self.container = {}
        self.container["pattern"] = None
        self.container["background_cells_color"] = None
        self.container["foreground_cells_color"] = None
        self.container["foreground_color"] = None
        self.container["background_color"] = None
        self.container["back_transparency"] = None
        self.container["fore_transparency"] = None
        params = locals()
        self.pattern = pattern
        if "pattern" in params:
            self.pattern = params["pattern"]

        self.background_cells_color = background_cells_color
        if "background_cells_color" in params:
            self.background_cells_color = params["background_cells_color"]

        self.foreground_cells_color = foreground_cells_color
        if "foreground_cells_color" in params:
            self.foreground_cells_color = params["foreground_cells_color"]

        self.foreground_color = foreground_color
        if "foreground_color" in params:
            self.foreground_color = params["foreground_color"]

        self.background_color = background_color
        if "background_color" in params:
            self.background_color = params["background_color"]

        self.back_transparency = back_transparency
        if "back_transparency" in params:
            self.back_transparency = params["back_transparency"]

        self.fore_transparency = fore_transparency
        if "fore_transparency" in params:
            self.fore_transparency = params["fore_transparency"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
