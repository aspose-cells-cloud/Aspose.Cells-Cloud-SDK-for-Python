# coding: utf-8
"""
<copyright company="Aspose" file="FillFormat.py">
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


class FillFormat(object):
    """
    Encapsulates the object that represents fill formatting for a shape.
    """

    swagger_types = {
        "type": "str",
        "solid_fill": "SolidFill",
        "pattern_fill": "PatternFill",
        "texture_fill": "TextureFill",
        "gradient_fill": "GradientFill",
        "image_data": "str",
    }

    attribute_map = {
        "type": "Type",
        "solid_fill": "SolidFill",
        "pattern_fill": "PatternFill",
        "texture_fill": "TextureFill",
        "gradient_fill": "GradientFill",
        "image_data": "ImageData",
    }

    @staticmethod
    def get_swagger_types():
        return FillFormat.swagger_types

    @staticmethod
    def get_attribute_map():
        return FillFormat.attribute_map

    def __init__(
        self,
        type=None,
        solid_fill=None,
        pattern_fill=None,
        texture_fill=None,
        gradient_fill=None,
        image_data=None,
        **kw
    ):
        """
        FillFormat - a model defined in Swagger
        """
        self.container = {}
        self.container["type"] = None
        self.container["solid_fill"] = None
        self.container["pattern_fill"] = None
        self.container["texture_fill"] = None
        self.container["gradient_fill"] = None
        self.container["image_data"] = None
        params = locals()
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
