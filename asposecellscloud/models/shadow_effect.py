# coding: utf-8
"""
<copyright company="Aspose" file="ShadowEffect.py">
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


class ShadowEffect(object):
    """
    This class specifies the shadow effect of the chart element or shape.
    """

    swagger_types = {
        "angle": "float",
        "blur": "float",
        "color": "CellsColor",
        "distance": "float",
        "preset_type": "str",
        "size": "float",
        "transparency": "float",
    }

    attribute_map = {
        "angle": "Angle",
        "blur": "Blur",
        "color": "Color",
        "distance": "Distance",
        "preset_type": "PresetType",
        "size": "Size",
        "transparency": "Transparency",
    }

    @staticmethod
    def get_swagger_types():
        return ShadowEffect.swagger_types

    @staticmethod
    def get_attribute_map():
        return ShadowEffect.attribute_map

    def __init__(
        self,
        angle=None,
        blur=None,
        color=None,
        distance=None,
        preset_type=None,
        size=None,
        transparency=None,
        **kw
    ):
        """
        ShadowEffect - a model defined in Swagger
        """
        self.container = {}
        self.container["angle"] = None
        self.container["blur"] = None
        self.container["color"] = None
        self.container["distance"] = None
        self.container["preset_type"] = None
        self.container["size"] = None
        self.container["transparency"] = None
        params = locals()
        self.angle = angle
        if "angle" in params:
            self.angle = params["angle"]

        self.blur = blur
        if "blur" in params:
            self.blur = params["blur"]

        self.color = color
        if "color" in params:
            self.color = params["color"]

        self.distance = distance
        if "distance" in params:
            self.distance = params["distance"]

        self.preset_type = preset_type
        if "preset_type" in params:
            self.preset_type = params["preset_type"]

        self.size = size
        if "size" in params:
            self.size = params["size"]

        self.transparency = transparency
        if "transparency" in params:
            self.transparency = params["transparency"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
