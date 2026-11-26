# coding: utf-8
"""
<copyright company="Aspose" file="GradientFill.py">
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


class GradientFill(object):
    """
    Represents the gradient fill.
    """

    swagger_types = {
        "fill_type": "str",
        "direction_type": "str",
        "angle": "float",
        "gradient_stops": "list[GradientFillStop]",
    }

    attribute_map = {
        "fill_type": "FillType",
        "direction_type": "DirectionType",
        "angle": "Angle",
        "gradient_stops": "GradientStops",
    }

    @staticmethod
    def get_swagger_types():
        return GradientFill.swagger_types

    @staticmethod
    def get_attribute_map():
        return GradientFill.attribute_map

    def __init__(
        self, fill_type=None, direction_type=None, angle=None, gradient_stops=None, **kw
    ):
        """
        GradientFill - a model defined in Swagger
        """
        self.container = {}
        self.container["fill_type"] = None
        self.container["direction_type"] = None
        self.container["angle"] = None
        self.container["gradient_stops"] = None
        params = locals()
        self.fill_type = fill_type
        if "fill_type" in params:
            self.fill_type = params["fill_type"]

        self.direction_type = direction_type
        if "direction_type" in params:
            self.direction_type = params["direction_type"]

        self.angle = angle
        if "angle" in params:
            self.angle = params["angle"]

        self.gradient_stops = gradient_stops
        if "gradient_stops" in params:
            self.gradient_stops = params["gradient_stops"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
