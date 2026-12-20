# coding: utf-8
"""
<copyright company="Aspose" file="RenderingWatermark.py">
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


class RenderingWatermark(object):
    """
    Watermark for rendering.
    """

    swagger_types = {
        "rotation": "float",
        "scale_to_page_percent": "int",
        "opacity": "float",
        "is_background": "bool",
        "text": "str",
        "font": "RenderingFont",
        "image": "list[int]",
        "h_alignment": "str",
        "v_alignment": "str",
        "offset_x": "float",
        "offset_y": "float",
    }

    attribute_map = {
        "rotation": "Rotation",
        "scale_to_page_percent": "ScaleToPagePercent",
        "opacity": "Opacity",
        "is_background": "IsBackground",
        "text": "Text",
        "font": "Font",
        "image": "Image",
        "h_alignment": "HAlignment",
        "v_alignment": "VAlignment",
        "offset_x": "OffsetX",
        "offset_y": "OffsetY",
    }

    @staticmethod
    def get_swagger_types():
        return RenderingWatermark.swagger_types

    @staticmethod
    def get_attribute_map():
        return RenderingWatermark.attribute_map

    def __init__(
        self,
        rotation=None,
        scale_to_page_percent=None,
        opacity=None,
        is_background=None,
        text=None,
        font=None,
        image=None,
        h_alignment=None,
        v_alignment=None,
        offset_x=None,
        offset_y=None,
        **kw
    ):
        """
        RenderingWatermark - a model defined in Swagger
        """
        self.container = {}
        self.container["rotation"] = None
        self.container["scale_to_page_percent"] = None
        self.container["opacity"] = None
        self.container["is_background"] = None
        self.container["text"] = None
        self.container["font"] = None
        self.container["image"] = None
        self.container["h_alignment"] = None
        self.container["v_alignment"] = None
        self.container["offset_x"] = None
        self.container["offset_y"] = None
        params = locals()
        self.rotation = rotation
        if "rotation" in params:
            self.rotation = params["rotation"]

        self.scale_to_page_percent = scale_to_page_percent
        if "scale_to_page_percent" in params:
            self.scale_to_page_percent = params["scale_to_page_percent"]

        self.opacity = opacity
        if "opacity" in params:
            self.opacity = params["opacity"]

        self.is_background = is_background
        if "is_background" in params:
            self.is_background = params["is_background"]

        self.text = text
        if "text" in params:
            self.text = params["text"]

        self.font = font
        if "font" in params:
            self.font = params["font"]

        self.image = image
        if "image" in params:
            self.image = params["image"]

        self.h_alignment = h_alignment
        if "h_alignment" in params:
            self.h_alignment = params["h_alignment"]

        self.v_alignment = v_alignment
        if "v_alignment" in params:
            self.v_alignment = params["v_alignment"]

        self.offset_x = offset_x
        if "offset_x" in params:
            self.offset_x = params["offset_x"]

        self.offset_y = offset_y
        if "offset_y" in params:
            self.offset_y = params["offset_y"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
