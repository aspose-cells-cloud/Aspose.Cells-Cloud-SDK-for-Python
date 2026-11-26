# coding: utf-8
"""
<copyright company="Aspose" file="RangeSetOutlineBorderRequest.py">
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


class RangeSetOutlineBorderRequest(object):
    """
    Indicates range set outline border request.
    """

    swagger_types = {
        "range": "Range",
        "border_edge": "str",
        "border_style": "str",
        "border_color": "Color",
    }

    attribute_map = {
        "range": "Range",
        "border_edge": "borderEdge",
        "border_style": "borderStyle",
        "border_color": "borderColor",
    }

    @staticmethod
    def get_swagger_types():
        return RangeSetOutlineBorderRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return RangeSetOutlineBorderRequest.attribute_map

    def __init__(
        self, range=None, border_edge=None, border_style=None, border_color=None, **kw
    ):
        """
        RangeSetOutlineBorderRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["range"] = None
        self.container["border_edge"] = None
        self.container["border_style"] = None
        self.container["border_color"] = None
        params = locals()
        self.range = range
        if "range" in params:
            self.range = params["range"]

        self.border_edge = border_edge
        if "border_edge" in params:
            self.border_edge = params["border_edge"]

        self.border_style = border_style
        if "border_style" in params:
            self.border_style = params["border_style"]

        self.border_color = border_color
        if "border_color" in params:
            self.border_color = params["border_color"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
