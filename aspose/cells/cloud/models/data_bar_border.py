# coding: utf-8
"""
<copyright company="Aspose" file="DataBarBorder.py">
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


class DataBarBorder(object):
    """
               Represents the border of the data bars specified by a conditional formatting
    rule.
    """

    swagger_types = {
        "color": "Color",
        "type": "str",
    }

    attribute_map = {
        "color": "Color",
        "type": "Type",
    }

    @staticmethod
    def get_swagger_types():
        return DataBarBorder.swagger_types

    @staticmethod
    def get_attribute_map():
        return DataBarBorder.attribute_map

    def __init__(self, color=None, type=None, **kw):
        """
        DataBarBorder - a model defined in Swagger
        """
        self.container = {}
        self.container["color"] = None
        self.container["type"] = None
        params = locals()
        self.color = color
        if "color" in params:
            self.color = params["color"]

        self.type = type
        if "type" in params:
            self.type = params["type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
