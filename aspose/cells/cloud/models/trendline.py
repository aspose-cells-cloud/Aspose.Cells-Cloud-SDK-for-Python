# coding: utf-8
"""
<copyright company="Aspose" file="Trendline.py">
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


class Trendline(Line):
    """
    Represents a trendline in a chart.
    """

    swagger_types = {
        "link": "Link",
        "backward": "float",
        "data_labels": "DataLabels",
        "display_equation": "bool",
        "display_r_squared": "bool",
        "forward": "float",
        "intercept": "float",
        "is_name_auto": "bool",
        "legend_entry": "LegendEntry",
        "name": "str",
        "order": "int",
        "period": "int",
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
        "link": "link",
        "backward": "Backward",
        "data_labels": "DataLabels",
        "display_equation": "DisplayEquation",
        "display_r_squared": "DisplayRSquared",
        "forward": "Forward",
        "intercept": "Intercept",
        "is_name_auto": "IsNameAuto",
        "legend_entry": "LegendEntry",
        "name": "Name",
        "order": "Order",
        "period": "Period",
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
        return Trendline.swagger_types

    @staticmethod
    def get_attribute_map():
        return Trendline.attribute_map

    def __init__(
        self,
        link=None,
        backward=None,
        data_labels=None,
        display_equation=None,
        display_r_squared=None,
        forward=None,
        intercept=None,
        is_name_auto=None,
        legend_entry=None,
        name=None,
        order=None,
        period=None,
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
        Trendline - a model defined in Swagger
        """
        self.container = {}
        self.container["link"] = None
        self.container["backward"] = None
        self.container["data_labels"] = None
        self.container["display_equation"] = None
        self.container["display_r_squared"] = None
        self.container["forward"] = None
        self.container["intercept"] = None
        self.container["is_name_auto"] = None
        self.container["legend_entry"] = None
        self.container["name"] = None
        self.container["order"] = None
        self.container["period"] = None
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

        self.backward = backward
        if "backward" in params:
            self.backward = params["backward"]

        self.data_labels = data_labels
        if "data_labels" in params:
            self.data_labels = params["data_labels"]

        self.display_equation = display_equation
        if "display_equation" in params:
            self.display_equation = params["display_equation"]

        self.display_r_squared = display_r_squared
        if "display_r_squared" in params:
            self.display_r_squared = params["display_r_squared"]

        self.forward = forward
        if "forward" in params:
            self.forward = params["forward"]

        self.intercept = intercept
        if "intercept" in params:
            self.intercept = params["intercept"]

        self.is_name_auto = is_name_auto
        if "is_name_auto" in params:
            self.is_name_auto = params["is_name_auto"]

        self.legend_entry = legend_entry
        if "legend_entry" in params:
            self.legend_entry = params["legend_entry"]

        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.order = order
        if "order" in params:
            self.order = params["order"]

        self.period = period
        if "period" in params:
            self.period = params["period"]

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
