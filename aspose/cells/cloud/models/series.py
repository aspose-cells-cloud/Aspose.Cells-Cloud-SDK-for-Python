# coding: utf-8
"""
<copyright company="Aspose" file="Series.py">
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


class Series(LinkElement):
    """
    Encapsulates the object that represents a single data series in a chart.
    """

    swagger_types = {
        "area": "Area",
        "bar3_d_shape_type": "str",
        "border": "Line",
        "bubble_scale": "int",
        "bubble_sizes": "str",
        "count_of_data_values": "int",
        "data_labels": "DataLabels",
        "display_name": "str",
        "doughnut_hole_size": "int",
        "down_bars": "DropBars",
        "drop_lines": "Line",
        "explosion": "int",
        "first_slice_angle": "int",
        "gap_width": "int",
        "has3_d_effect": "bool",
        "has_drop_lines": "bool",
        "has_hi_lo_lines": "bool",
        "has_leader_lines": "bool",
        "has_radar_axis_labels": "bool",
        "has_series_lines": "bool",
        "has_up_down_bars": "bool",
        "hi_lo_lines": "Line",
        "is_auto_split": "bool",
        "is_color_varied": "bool",
        "leader_lines": "Line",
        "legend_entry": "LegendEntry",
        "marker": "Marker",
        "name": "str",
        "overlap": "int",
        "plot_on_second_axis": "bool",
        "points": "LinkElement",
        "second_plot_size": "int",
        "series_lines": "Line",
        "shadow": "bool",
        "show_negative_bubbles": "bool",
        "size_represents": "str",
        "smooth": "bool",
        "split_type": "str",
        "split_value": "float",
        "trend_lines": "Trendlines",
        "type": "str",
        "up_bars": "DropBars",
        "values": "str",
        "x_error_bar": "ErrorBar",
        "x_values": "str",
        "y_error_bar": "ErrorBar",
        "link": "Link",
    }

    attribute_map = {
        "area": "Area",
        "bar3_d_shape_type": "Bar3DShapeType",
        "border": "Border",
        "bubble_scale": "BubbleScale",
        "bubble_sizes": "BubbleSizes",
        "count_of_data_values": "CountOfDataValues",
        "data_labels": "DataLabels",
        "display_name": "DisplayName",
        "doughnut_hole_size": "DoughnutHoleSize",
        "down_bars": "DownBars",
        "drop_lines": "DropLines",
        "explosion": "Explosion",
        "first_slice_angle": "FirstSliceAngle",
        "gap_width": "GapWidth",
        "has3_d_effect": "Has3DEffect",
        "has_drop_lines": "HasDropLines",
        "has_hi_lo_lines": "HasHiLoLines",
        "has_leader_lines": "HasLeaderLines",
        "has_radar_axis_labels": "HasRadarAxisLabels",
        "has_series_lines": "HasSeriesLines",
        "has_up_down_bars": "HasUpDownBars",
        "hi_lo_lines": "HiLoLines",
        "is_auto_split": "IsAutoSplit",
        "is_color_varied": "IsColorVaried",
        "leader_lines": "LeaderLines",
        "legend_entry": "LegendEntry",
        "marker": "Marker",
        "name": "Name",
        "overlap": "Overlap",
        "plot_on_second_axis": "PlotOnSecondAxis",
        "points": "Points",
        "second_plot_size": "SecondPlotSize",
        "series_lines": "SeriesLines",
        "shadow": "Shadow",
        "show_negative_bubbles": "ShowNegativeBubbles",
        "size_represents": "SizeRepresents",
        "smooth": "Smooth",
        "split_type": "SplitType",
        "split_value": "SplitValue",
        "trend_lines": "TrendLines",
        "type": "Type",
        "up_bars": "UpBars",
        "values": "Values",
        "x_error_bar": "XErrorBar",
        "x_values": "XValues",
        "y_error_bar": "YErrorBar",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return Series.swagger_types

    @staticmethod
    def get_attribute_map():
        return Series.attribute_map

    def __init__(
        self,
        area=None,
        bar3_d_shape_type=None,
        border=None,
        bubble_scale=None,
        bubble_sizes=None,
        count_of_data_values=None,
        data_labels=None,
        display_name=None,
        doughnut_hole_size=None,
        down_bars=None,
        drop_lines=None,
        explosion=None,
        first_slice_angle=None,
        gap_width=None,
        has3_d_effect=None,
        has_drop_lines=None,
        has_hi_lo_lines=None,
        has_leader_lines=None,
        has_radar_axis_labels=None,
        has_series_lines=None,
        has_up_down_bars=None,
        hi_lo_lines=None,
        is_auto_split=None,
        is_color_varied=None,
        leader_lines=None,
        legend_entry=None,
        marker=None,
        name=None,
        overlap=None,
        plot_on_second_axis=None,
        points=None,
        second_plot_size=None,
        series_lines=None,
        shadow=None,
        show_negative_bubbles=None,
        size_represents=None,
        smooth=None,
        split_type=None,
        split_value=None,
        trend_lines=None,
        type=None,
        up_bars=None,
        values=None,
        x_error_bar=None,
        x_values=None,
        y_error_bar=None,
        link=None,
        **kw
    ):
        """
        Series - a model defined in Swagger
        """
        self.container = {}
        self.container["area"] = None
        self.container["bar3_d_shape_type"] = None
        self.container["border"] = None
        self.container["bubble_scale"] = None
        self.container["bubble_sizes"] = None
        self.container["count_of_data_values"] = None
        self.container["data_labels"] = None
        self.container["display_name"] = None
        self.container["doughnut_hole_size"] = None
        self.container["down_bars"] = None
        self.container["drop_lines"] = None
        self.container["explosion"] = None
        self.container["first_slice_angle"] = None
        self.container["gap_width"] = None
        self.container["has3_d_effect"] = None
        self.container["has_drop_lines"] = None
        self.container["has_hi_lo_lines"] = None
        self.container["has_leader_lines"] = None
        self.container["has_radar_axis_labels"] = None
        self.container["has_series_lines"] = None
        self.container["has_up_down_bars"] = None
        self.container["hi_lo_lines"] = None
        self.container["is_auto_split"] = None
        self.container["is_color_varied"] = None
        self.container["leader_lines"] = None
        self.container["legend_entry"] = None
        self.container["marker"] = None
        self.container["name"] = None
        self.container["overlap"] = None
        self.container["plot_on_second_axis"] = None
        self.container["points"] = None
        self.container["second_plot_size"] = None
        self.container["series_lines"] = None
        self.container["shadow"] = None
        self.container["show_negative_bubbles"] = None
        self.container["size_represents"] = None
        self.container["smooth"] = None
        self.container["split_type"] = None
        self.container["split_value"] = None
        self.container["trend_lines"] = None
        self.container["type"] = None
        self.container["up_bars"] = None
        self.container["values"] = None
        self.container["x_error_bar"] = None
        self.container["x_values"] = None
        self.container["y_error_bar"] = None
        self.container["link"] = None
        params = locals()
        self.area = area
        if "area" in params:
            self.area = params["area"]

        self.bar3_d_shape_type = bar3_d_shape_type
        if "bar3_d_shape_type" in params:
            self.bar3_d_shape_type = params["bar3_d_shape_type"]

        self.border = border
        if "border" in params:
            self.border = params["border"]

        self.bubble_scale = bubble_scale
        if "bubble_scale" in params:
            self.bubble_scale = params["bubble_scale"]

        self.bubble_sizes = bubble_sizes
        if "bubble_sizes" in params:
            self.bubble_sizes = params["bubble_sizes"]

        self.count_of_data_values = count_of_data_values
        if "count_of_data_values" in params:
            self.count_of_data_values = params["count_of_data_values"]

        self.data_labels = data_labels
        if "data_labels" in params:
            self.data_labels = params["data_labels"]

        self.display_name = display_name
        if "display_name" in params:
            self.display_name = params["display_name"]

        self.doughnut_hole_size = doughnut_hole_size
        if "doughnut_hole_size" in params:
            self.doughnut_hole_size = params["doughnut_hole_size"]

        self.down_bars = down_bars
        if "down_bars" in params:
            self.down_bars = params["down_bars"]

        self.drop_lines = drop_lines
        if "drop_lines" in params:
            self.drop_lines = params["drop_lines"]

        self.explosion = explosion
        if "explosion" in params:
            self.explosion = params["explosion"]

        self.first_slice_angle = first_slice_angle
        if "first_slice_angle" in params:
            self.first_slice_angle = params["first_slice_angle"]

        self.gap_width = gap_width
        if "gap_width" in params:
            self.gap_width = params["gap_width"]

        self.has3_d_effect = has3_d_effect
        if "has3_d_effect" in params:
            self.has3_d_effect = params["has3_d_effect"]

        self.has_drop_lines = has_drop_lines
        if "has_drop_lines" in params:
            self.has_drop_lines = params["has_drop_lines"]

        self.has_hi_lo_lines = has_hi_lo_lines
        if "has_hi_lo_lines" in params:
            self.has_hi_lo_lines = params["has_hi_lo_lines"]

        self.has_leader_lines = has_leader_lines
        if "has_leader_lines" in params:
            self.has_leader_lines = params["has_leader_lines"]

        self.has_radar_axis_labels = has_radar_axis_labels
        if "has_radar_axis_labels" in params:
            self.has_radar_axis_labels = params["has_radar_axis_labels"]

        self.has_series_lines = has_series_lines
        if "has_series_lines" in params:
            self.has_series_lines = params["has_series_lines"]

        self.has_up_down_bars = has_up_down_bars
        if "has_up_down_bars" in params:
            self.has_up_down_bars = params["has_up_down_bars"]

        self.hi_lo_lines = hi_lo_lines
        if "hi_lo_lines" in params:
            self.hi_lo_lines = params["hi_lo_lines"]

        self.is_auto_split = is_auto_split
        if "is_auto_split" in params:
            self.is_auto_split = params["is_auto_split"]

        self.is_color_varied = is_color_varied
        if "is_color_varied" in params:
            self.is_color_varied = params["is_color_varied"]

        self.leader_lines = leader_lines
        if "leader_lines" in params:
            self.leader_lines = params["leader_lines"]

        self.legend_entry = legend_entry
        if "legend_entry" in params:
            self.legend_entry = params["legend_entry"]

        self.marker = marker
        if "marker" in params:
            self.marker = params["marker"]

        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.overlap = overlap
        if "overlap" in params:
            self.overlap = params["overlap"]

        self.plot_on_second_axis = plot_on_second_axis
        if "plot_on_second_axis" in params:
            self.plot_on_second_axis = params["plot_on_second_axis"]

        self.points = points
        if "points" in params:
            self.points = params["points"]

        self.second_plot_size = second_plot_size
        if "second_plot_size" in params:
            self.second_plot_size = params["second_plot_size"]

        self.series_lines = series_lines
        if "series_lines" in params:
            self.series_lines = params["series_lines"]

        self.shadow = shadow
        if "shadow" in params:
            self.shadow = params["shadow"]

        self.show_negative_bubbles = show_negative_bubbles
        if "show_negative_bubbles" in params:
            self.show_negative_bubbles = params["show_negative_bubbles"]

        self.size_represents = size_represents
        if "size_represents" in params:
            self.size_represents = params["size_represents"]

        self.smooth = smooth
        if "smooth" in params:
            self.smooth = params["smooth"]

        self.split_type = split_type
        if "split_type" in params:
            self.split_type = params["split_type"]

        self.split_value = split_value
        if "split_value" in params:
            self.split_value = params["split_value"]

        self.trend_lines = trend_lines
        if "trend_lines" in params:
            self.trend_lines = params["trend_lines"]

        self.type = type
        if "type" in params:
            self.type = params["type"]

        self.up_bars = up_bars
        if "up_bars" in params:
            self.up_bars = params["up_bars"]

        self.values = values
        if "values" in params:
            self.values = params["values"]

        self.x_error_bar = x_error_bar
        if "x_error_bar" in params:
            self.x_error_bar = params["x_error_bar"]

        self.x_values = x_values
        if "x_values" in params:
            self.x_values = params["x_values"]

        self.y_error_bar = y_error_bar
        if "y_error_bar" in params:
            self.y_error_bar = params["y_error_bar"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
