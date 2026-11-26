# coding: utf-8
"""
<copyright company="Aspose" file="Marker.py">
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


class Marker(object):
    """
    Represents the marker in a line chart, scatter chart, or radar chart.
    """

    swagger_types = {
        "border": "Line",
        "area": "Area",
        "marker_size": "int",
        "marker_style": "str",
    }

    attribute_map = {
        "border": "Border",
        "area": "Area",
        "marker_size": "MarkerSize",
        "marker_style": "MarkerStyle",
    }

    @staticmethod
    def get_swagger_types():
        return Marker.swagger_types

    @staticmethod
    def get_attribute_map():
        return Marker.attribute_map

    def __init__(
        self, border=None, area=None, marker_size=None, marker_style=None, **kw
    ):
        """
        Marker - a model defined in Swagger
        """
        self.container = {}
        self.container["border"] = None
        self.container["area"] = None
        self.container["marker_size"] = None
        self.container["marker_style"] = None
        params = locals()
        self.border = border
        if "border" in params:
            self.border = params["border"]

        self.area = area
        if "area" in params:
            self.area = params["area"]

        self.marker_size = marker_size
        if "marker_size" in params:
            self.marker_size = params["marker_size"]

        self.marker_style = marker_style
        if "marker_style" in params:
            self.marker_style = params["marker_style"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
