# coding: utf-8
"""
<copyright company="Aspose" file="TilePicOption.py">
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


class TilePicOption(object):
    """
    Represents tile picture as texture.
    """

    swagger_types = {
        "offset_x": "float",
        "offset_y": "float",
        "scale_x": "float",
        "scale_y": "float",
        "alignment_type": "str",
        "mirror_type": "str",
    }

    attribute_map = {
        "offset_x": "OffsetX",
        "offset_y": "OffsetY",
        "scale_x": "ScaleX",
        "scale_y": "ScaleY",
        "alignment_type": "AlignmentType",
        "mirror_type": "MirrorType",
    }

    @staticmethod
    def get_swagger_types():
        return TilePicOption.swagger_types

    @staticmethod
    def get_attribute_map():
        return TilePicOption.attribute_map

    def __init__(
        self,
        offset_x=None,
        offset_y=None,
        scale_x=None,
        scale_y=None,
        alignment_type=None,
        mirror_type=None,
        **kw
    ):
        """
        TilePicOption - a model defined in Swagger
        """
        self.container = {}
        self.container["offset_x"] = None
        self.container["offset_y"] = None
        self.container["scale_x"] = None
        self.container["scale_y"] = None
        self.container["alignment_type"] = None
        self.container["mirror_type"] = None
        params = locals()
        self.offset_x = offset_x
        if "offset_x" in params:
            self.offset_x = params["offset_x"]

        self.offset_y = offset_y
        if "offset_y" in params:
            self.offset_y = params["offset_y"]

        self.scale_x = scale_x
        if "scale_x" in params:
            self.scale_x = params["scale_x"]

        self.scale_y = scale_y
        if "scale_y" in params:
            self.scale_y = params["scale_y"]

        self.alignment_type = alignment_type
        if "alignment_type" in params:
            self.alignment_type = params["alignment_type"]

        self.mirror_type = mirror_type
        if "mirror_type" in params:
            self.mirror_type = params["mirror_type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
