# coding: utf-8
"""
<copyright company="Aspose" file="ChartPoint.py">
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
from .link_element import LinkElement


class ChartPoint(LinkElement):
    """
    Represents a single point in a series in a chart.
    """

    swagger_types = {
        "area": "Area",
        "border": "Line",
        "data_labels": "DataLabels",
        "explosion": "int",
        "marker": "Marker",
        "shadow": "bool",
        "x_value": "object",
        "y_value": "object",
        "is_in_secondary_plot": "bool",
        "link": "Link",
    }

    attribute_map = {
        "area": "Area",
        "border": "Border",
        "data_labels": "DataLabels",
        "explosion": "Explosion",
        "marker": "Marker",
        "shadow": "Shadow",
        "x_value": "XValue",
        "y_value": "YValue",
        "is_in_secondary_plot": "IsInSecondaryPlot",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return ChartPoint.swagger_types

    @staticmethod
    def get_attribute_map():
        return ChartPoint.attribute_map

    def __init__(
        self,
        area=None,
        border=None,
        data_labels=None,
        explosion=None,
        marker=None,
        shadow=None,
        x_value=None,
        y_value=None,
        is_in_secondary_plot=None,
        link=None,
        **kw
    ):
        """
        ChartPoint - a model defined in Swagger
        """
        self.container = {}
        self.container["area"] = None
        self.container["border"] = None
        self.container["data_labels"] = None
        self.container["explosion"] = None
        self.container["marker"] = None
        self.container["shadow"] = None
        self.container["x_value"] = None
        self.container["y_value"] = None
        self.container["is_in_secondary_plot"] = None
        self.container["link"] = None
        params = locals()
        self.area = area
        if "area" in params:
            self.area = params["area"]

        self.border = border
        if "border" in params:
            self.border = params["border"]

        self.data_labels = data_labels
        if "data_labels" in params:
            self.data_labels = params["data_labels"]

        self.explosion = explosion
        if "explosion" in params:
            self.explosion = params["explosion"]

        self.marker = marker
        if "marker" in params:
            self.marker = params["marker"]

        self.shadow = shadow
        if "shadow" in params:
            self.shadow = params["shadow"]

        self.x_value = x_value
        if "x_value" in params:
            self.x_value = params["x_value"]

        self.y_value = y_value
        if "y_value" in params:
            self.y_value = params["y_value"]

        self.is_in_secondary_plot = is_in_secondary_plot
        if "is_in_secondary_plot" in params:
            self.is_in_secondary_plot = params["is_in_secondary_plot"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
