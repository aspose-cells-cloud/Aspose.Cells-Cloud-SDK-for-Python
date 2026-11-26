# coding: utf-8
"""
<copyright company="Aspose" file="SolidFill.py">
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


class SolidFill(object):
    """
    Encapsulates the object that represents solid fill format
    """

    swagger_types = {
        "color": "Color",
        "cells_color": "CellsColor",
        "transparency": "float",
    }

    attribute_map = {
        "color": "Color",
        "cells_color": "CellsColor",
        "transparency": "Transparency",
    }

    @staticmethod
    def get_swagger_types():
        return SolidFill.swagger_types

    @staticmethod
    def get_attribute_map():
        return SolidFill.attribute_map

    def __init__(self, color=None, cells_color=None, transparency=None, **kw):
        """
        SolidFill - a model defined in Swagger
        """
        self.container = {}
        self.container["color"] = None
        self.container["cells_color"] = None
        self.container["transparency"] = None
        params = locals()
        self.color = color
        if "color" in params:
            self.color = params["color"]

        self.cells_color = cells_color
        if "cells_color" in params:
            self.cells_color = params["cells_color"]

        self.transparency = transparency
        if "transparency" in params:
            self.transparency = params["transparency"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
