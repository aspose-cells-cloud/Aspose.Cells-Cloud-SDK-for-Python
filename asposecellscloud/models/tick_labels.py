# coding: utf-8
"""
<copyright company="Aspose" file="TickLabels.py">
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


class TickLabels(LinkElement):
    """
    Represents the tick-mark labels associated with tick marks on a chart axis.
    """

    swagger_types = {
        "auto_scale_font": "bool",
        "background_mode": "str",
        "font": "Font",
        "number": "int",
        "number_format": "str",
        "number_format_linked": "bool",
        "offset": "int",
        "rotation_angle": "int",
        "text_direction": "str",
        "reading_order": "str",
        "direction_type": "str",
        "link": "Link",
    }

    attribute_map = {
        "auto_scale_font": "AutoScaleFont",
        "background_mode": "BackgroundMode",
        "font": "Font",
        "number": "Number",
        "number_format": "NumberFormat",
        "number_format_linked": "NumberFormatLinked",
        "offset": "Offset",
        "rotation_angle": "RotationAngle",
        "text_direction": "TextDirection",
        "reading_order": "ReadingOrder",
        "direction_type": "DirectionType",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return TickLabels.swagger_types

    @staticmethod
    def get_attribute_map():
        return TickLabels.attribute_map

    def __init__(
        self,
        auto_scale_font=None,
        background_mode=None,
        font=None,
        number=None,
        number_format=None,
        number_format_linked=None,
        offset=None,
        rotation_angle=None,
        text_direction=None,
        reading_order=None,
        direction_type=None,
        link=None,
        **kw
    ):
        """
        TickLabels - a model defined in Swagger
        """
        self.container = {}
        self.container["auto_scale_font"] = None
        self.container["background_mode"] = None
        self.container["font"] = None
        self.container["number"] = None
        self.container["number_format"] = None
        self.container["number_format_linked"] = None
        self.container["offset"] = None
        self.container["rotation_angle"] = None
        self.container["text_direction"] = None
        self.container["reading_order"] = None
        self.container["direction_type"] = None
        self.container["link"] = None
        params = locals()
        self.auto_scale_font = auto_scale_font
        if "auto_scale_font" in params:
            self.auto_scale_font = params["auto_scale_font"]

        self.background_mode = background_mode
        if "background_mode" in params:
            self.background_mode = params["background_mode"]

        self.font = font
        if "font" in params:
            self.font = params["font"]

        self.number = number
        if "number" in params:
            self.number = params["number"]

        self.number_format = number_format
        if "number_format" in params:
            self.number_format = params["number_format"]

        self.number_format_linked = number_format_linked
        if "number_format_linked" in params:
            self.number_format_linked = params["number_format_linked"]

        self.offset = offset
        if "offset" in params:
            self.offset = params["offset"]

        self.rotation_angle = rotation_angle
        if "rotation_angle" in params:
            self.rotation_angle = params["rotation_angle"]

        self.text_direction = text_direction
        if "text_direction" in params:
            self.text_direction = params["text_direction"]

        self.reading_order = reading_order
        if "reading_order" in params:
            self.reading_order = params["reading_order"]

        self.direction_type = direction_type
        if "direction_type" in params:
            self.direction_type = params["direction_type"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
