# coding: utf-8
"""
<copyright company="Aspose" file="LineFormat.py">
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
from .fill_format import FillFormat


class LineFormat(FillFormat):
    """
    Represents all setting of the line.
    """

    swagger_types = {
        "begin_arrowhead_length": "str",
        "begin_arrowhead_style": "str",
        "begin_arrowhead_width": "str",
        "cap_type": "str",
        "compound_type": "str",
        "dash_style": "str",
        "end_arrowhead_length": "str",
        "end_arrowhead_style": "str",
        "end_arrowhead_width": "str",
        "join_type": "str",
        "weight": "float",
        "type": "str",
        "solid_fill": "SolidFill",
        "pattern_fill": "PatternFill",
        "texture_fill": "TextureFill",
        "gradient_fill": "GradientFill",
        "image_data": "str",
    }

    attribute_map = {
        "begin_arrowhead_length": "BeginArrowheadLength",
        "begin_arrowhead_style": "BeginArrowheadStyle",
        "begin_arrowhead_width": "BeginArrowheadWidth",
        "cap_type": "CapType",
        "compound_type": "CompoundType",
        "dash_style": "DashStyle",
        "end_arrowhead_length": "EndArrowheadLength",
        "end_arrowhead_style": "EndArrowheadStyle",
        "end_arrowhead_width": "EndArrowheadWidth",
        "join_type": "JoinType",
        "weight": "Weight",
        "type": "Type",
        "solid_fill": "SolidFill",
        "pattern_fill": "PatternFill",
        "texture_fill": "TextureFill",
        "gradient_fill": "GradientFill",
        "image_data": "ImageData",
    }

    @staticmethod
    def get_swagger_types():
        return LineFormat.swagger_types

    @staticmethod
    def get_attribute_map():
        return LineFormat.attribute_map

    def __init__(
        self,
        begin_arrowhead_length=None,
        begin_arrowhead_style=None,
        begin_arrowhead_width=None,
        cap_type=None,
        compound_type=None,
        dash_style=None,
        end_arrowhead_length=None,
        end_arrowhead_style=None,
        end_arrowhead_width=None,
        join_type=None,
        weight=None,
        type=None,
        solid_fill=None,
        pattern_fill=None,
        texture_fill=None,
        gradient_fill=None,
        image_data=None,
        **kw
    ):
        """
        LineFormat - a model defined in Swagger
        """
        self.container = {}
        self.container["begin_arrowhead_length"] = None
        self.container["begin_arrowhead_style"] = None
        self.container["begin_arrowhead_width"] = None
        self.container["cap_type"] = None
        self.container["compound_type"] = None
        self.container["dash_style"] = None
        self.container["end_arrowhead_length"] = None
        self.container["end_arrowhead_style"] = None
        self.container["end_arrowhead_width"] = None
        self.container["join_type"] = None
        self.container["weight"] = None
        self.container["type"] = None
        self.container["solid_fill"] = None
        self.container["pattern_fill"] = None
        self.container["texture_fill"] = None
        self.container["gradient_fill"] = None
        self.container["image_data"] = None
        params = locals()
        self.begin_arrowhead_length = begin_arrowhead_length
        if "begin_arrowhead_length" in params:
            self.begin_arrowhead_length = params["begin_arrowhead_length"]

        self.begin_arrowhead_style = begin_arrowhead_style
        if "begin_arrowhead_style" in params:
            self.begin_arrowhead_style = params["begin_arrowhead_style"]

        self.begin_arrowhead_width = begin_arrowhead_width
        if "begin_arrowhead_width" in params:
            self.begin_arrowhead_width = params["begin_arrowhead_width"]

        self.cap_type = cap_type
        if "cap_type" in params:
            self.cap_type = params["cap_type"]

        self.compound_type = compound_type
        if "compound_type" in params:
            self.compound_type = params["compound_type"]

        self.dash_style = dash_style
        if "dash_style" in params:
            self.dash_style = params["dash_style"]

        self.end_arrowhead_length = end_arrowhead_length
        if "end_arrowhead_length" in params:
            self.end_arrowhead_length = params["end_arrowhead_length"]

        self.end_arrowhead_style = end_arrowhead_style
        if "end_arrowhead_style" in params:
            self.end_arrowhead_style = params["end_arrowhead_style"]

        self.end_arrowhead_width = end_arrowhead_width
        if "end_arrowhead_width" in params:
            self.end_arrowhead_width = params["end_arrowhead_width"]

        self.join_type = join_type
        if "join_type" in params:
            self.join_type = params["join_type"]

        self.weight = weight
        if "weight" in params:
            self.weight = params["weight"]

        self.type = type
        if "type" in params:
            self.type = params["type"]

        self.solid_fill = solid_fill
        if "solid_fill" in params:
            self.solid_fill = params["solid_fill"]

        self.pattern_fill = pattern_fill
        if "pattern_fill" in params:
            self.pattern_fill = params["pattern_fill"]

        self.texture_fill = texture_fill
        if "texture_fill" in params:
            self.texture_fill = params["texture_fill"]

        self.gradient_fill = gradient_fill
        if "gradient_fill" in params:
            self.gradient_fill = params["gradient_fill"]

        self.image_data = image_data
        if "image_data" in params:
            self.image_data = params["image_data"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
