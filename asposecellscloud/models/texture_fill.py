# coding: utf-8
"""
<copyright company="Aspose" file="TextureFill.py">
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


class TextureFill(object):
    """
    Encapsulates the object that represents texture fill format
    """

    swagger_types = {
        "type": "str",
        "transparency": "float",
        "scale": "float",
        "tile_pic_option": "TilePicOption",
        "pic_format_option": "PicFormatOption",
        "image": "LinkElement",
    }

    attribute_map = {
        "type": "Type",
        "transparency": "Transparency",
        "scale": "Scale",
        "tile_pic_option": "TilePicOption",
        "pic_format_option": "PicFormatOption",
        "image": "Image",
    }

    @staticmethod
    def get_swagger_types():
        return TextureFill.swagger_types

    @staticmethod
    def get_attribute_map():
        return TextureFill.attribute_map

    def __init__(
        self,
        type=None,
        transparency=None,
        scale=None,
        tile_pic_option=None,
        pic_format_option=None,
        image=None,
        **kw
    ):
        """
        TextureFill - a model defined in Swagger
        """
        self.container = {}
        self.container["type"] = None
        self.container["transparency"] = None
        self.container["scale"] = None
        self.container["tile_pic_option"] = None
        self.container["pic_format_option"] = None
        self.container["image"] = None
        params = locals()
        self.type = type
        if "type" in params:
            self.type = params["type"]

        self.transparency = transparency
        if "transparency" in params:
            self.transparency = params["transparency"]

        self.scale = scale
        if "scale" in params:
            self.scale = params["scale"]

        self.tile_pic_option = tile_pic_option
        if "tile_pic_option" in params:
            self.tile_pic_option = params["tile_pic_option"]

        self.pic_format_option = pic_format_option
        if "pic_format_option" in params:
            self.pic_format_option = params["pic_format_option"]

        self.image = image
        if "image" in params:
            self.image = params["image"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
