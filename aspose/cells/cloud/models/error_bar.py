# coding: utf-8
"""
<copyright company="Aspose" file="ErrorBar.py">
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
from .line import Line


class ErrorBar(Line):
    """
    Represents error bar of data series.
    """

    swagger_types = {
        "link": "Link",
        "amount": "float",
        "display_type": "str",
        "minus_value": "str",
        "plus_value": "str",
        "show_marker_t_top": "bool",
        "type": "str",
        "begin_arrow_length": "str",
        "begin_arrow_width": "str",
        "begin_type": "str",
        "cap_type": "str",
        "color": "Color",
        "compound_type": "str",
        "dash_type": "str",
        "end_arrow_length": "str",
        "end_arrow_width": "str",
        "end_type": "str",
        "gradient_fill": "GradientFill",
        "is_auto": "bool",
        "is_automatic_color": "bool",
        "is_visible": "bool",
        "join_type": "str",
        "style": "str",
        "transparency": "float",
        "weight": "str",
        "weight_pt": "float",
    }

    attribute_map = {
        "link": "Link",
        "amount": "Amount",
        "display_type": "DisplayType",
        "minus_value": "MinusValue",
        "plus_value": "PlusValue",
        "show_marker_t_top": "ShowMarkerTTop",
        "type": "Type",
        "begin_arrow_length": "BeginArrowLength",
        "begin_arrow_width": "BeginArrowWidth",
        "begin_type": "BeginType",
        "cap_type": "CapType",
        "color": "Color",
        "compound_type": "CompoundType",
        "dash_type": "DashType",
        "end_arrow_length": "EndArrowLength",
        "end_arrow_width": "EndArrowWidth",
        "end_type": "EndType",
        "gradient_fill": "GradientFill",
        "is_auto": "IsAuto",
        "is_automatic_color": "IsAutomaticColor",
        "is_visible": "IsVisible",
        "join_type": "JoinType",
        "style": "Style",
        "transparency": "Transparency",
        "weight": "Weight",
        "weight_pt": "WeightPt",
    }

    @staticmethod
    def get_swagger_types():
        return ErrorBar.swagger_types

    @staticmethod
    def get_attribute_map():
        return ErrorBar.attribute_map

    def __init__(
        self,
        link=None,
        amount=None,
        display_type=None,
        minus_value=None,
        plus_value=None,
        show_marker_t_top=None,
        type=None,
        begin_arrow_length=None,
        begin_arrow_width=None,
        begin_type=None,
        cap_type=None,
        color=None,
        compound_type=None,
        dash_type=None,
        end_arrow_length=None,
        end_arrow_width=None,
        end_type=None,
        gradient_fill=None,
        is_auto=None,
        is_automatic_color=None,
        is_visible=None,
        join_type=None,
        style=None,
        transparency=None,
        weight=None,
        weight_pt=None,
        **kw
    ):
        """
        ErrorBar - a model defined in Swagger
        """
        self.container = {}
        self.container["link"] = None
        self.container["amount"] = None
        self.container["display_type"] = None
        self.container["minus_value"] = None
        self.container["plus_value"] = None
        self.container["show_marker_t_top"] = None
        self.container["type"] = None
        self.container["begin_arrow_length"] = None
        self.container["begin_arrow_width"] = None
        self.container["begin_type"] = None
        self.container["cap_type"] = None
        self.container["color"] = None
        self.container["compound_type"] = None
        self.container["dash_type"] = None
        self.container["end_arrow_length"] = None
        self.container["end_arrow_width"] = None
        self.container["end_type"] = None
        self.container["gradient_fill"] = None
        self.container["is_auto"] = None
        self.container["is_automatic_color"] = None
        self.container["is_visible"] = None
        self.container["join_type"] = None
        self.container["style"] = None
        self.container["transparency"] = None
        self.container["weight"] = None
        self.container["weight_pt"] = None
        params = locals()
        self.link = link
        if "link" in params:
            self.link = params["link"]

        self.amount = amount
        if "amount" in params:
            self.amount = params["amount"]

        self.display_type = display_type
        if "display_type" in params:
            self.display_type = params["display_type"]

        self.minus_value = minus_value
        if "minus_value" in params:
            self.minus_value = params["minus_value"]

        self.plus_value = plus_value
        if "plus_value" in params:
            self.plus_value = params["plus_value"]

        self.show_marker_t_top = show_marker_t_top
        if "show_marker_t_top" in params:
            self.show_marker_t_top = params["show_marker_t_top"]

        self.type = type
        if "type" in params:
            self.type = params["type"]

        self.begin_arrow_length = begin_arrow_length
        if "begin_arrow_length" in params:
            self.begin_arrow_length = params["begin_arrow_length"]

        self.begin_arrow_width = begin_arrow_width
        if "begin_arrow_width" in params:
            self.begin_arrow_width = params["begin_arrow_width"]

        self.begin_type = begin_type
        if "begin_type" in params:
            self.begin_type = params["begin_type"]

        self.cap_type = cap_type
        if "cap_type" in params:
            self.cap_type = params["cap_type"]

        self.color = color
        if "color" in params:
            self.color = params["color"]

        self.compound_type = compound_type
        if "compound_type" in params:
            self.compound_type = params["compound_type"]

        self.dash_type = dash_type
        if "dash_type" in params:
            self.dash_type = params["dash_type"]

        self.end_arrow_length = end_arrow_length
        if "end_arrow_length" in params:
            self.end_arrow_length = params["end_arrow_length"]

        self.end_arrow_width = end_arrow_width
        if "end_arrow_width" in params:
            self.end_arrow_width = params["end_arrow_width"]

        self.end_type = end_type
        if "end_type" in params:
            self.end_type = params["end_type"]

        self.gradient_fill = gradient_fill
        if "gradient_fill" in params:
            self.gradient_fill = params["gradient_fill"]

        self.is_auto = is_auto
        if "is_auto" in params:
            self.is_auto = params["is_auto"]

        self.is_automatic_color = is_automatic_color
        if "is_automatic_color" in params:
            self.is_automatic_color = params["is_automatic_color"]

        self.is_visible = is_visible
        if "is_visible" in params:
            self.is_visible = params["is_visible"]

        self.join_type = join_type
        if "join_type" in params:
            self.join_type = params["join_type"]

        self.style = style
        if "style" in params:
            self.style = params["style"]

        self.transparency = transparency
        if "transparency" in params:
            self.transparency = params["transparency"]

        self.weight = weight
        if "weight" in params:
            self.weight = params["weight"]

        self.weight_pt = weight_pt
        if "weight_pt" in params:
            self.weight_pt = params["weight_pt"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
