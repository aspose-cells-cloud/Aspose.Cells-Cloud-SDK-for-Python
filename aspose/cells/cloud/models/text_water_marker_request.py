# coding: utf-8
"""
<copyright company="Aspose" file="TextWaterMarkerRequest.py">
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


class TextWaterMarkerRequest(object):
    """
    Indicates text water marker request.
    """

    swagger_types = {
        "text": "str",
        "font_name": "str",
        "font_size": "int",
        "height": "int",
        "width": "int",
        "image_adapt_option": "str",
    }

    attribute_map = {
        "text": "Text",
        "font_name": "FontName",
        "font_size": "FontSize",
        "height": "Height",
        "width": "Width",
        "image_adapt_option": "ImageAdaptOption",
    }

    @staticmethod
    def get_swagger_types():
        return TextWaterMarkerRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return TextWaterMarkerRequest.attribute_map

    def __init__(
        self,
        text=None,
        font_name=None,
        font_size=None,
        height=None,
        width=None,
        image_adapt_option=None,
        **kw
    ):
        """
        TextWaterMarkerRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["text"] = None
        self.container["font_name"] = None
        self.container["font_size"] = None
        self.container["height"] = None
        self.container["width"] = None
        self.container["image_adapt_option"] = None
        params = locals()
        self.text = text
        if "text" in params:
            self.text = params["text"]

        self.font_name = font_name
        if "font_name" in params:
            self.font_name = params["font_name"]

        self.font_size = font_size
        if "font_size" in params:
            self.font_size = params["font_size"]

        self.height = height
        if "height" in params:
            self.height = params["height"]

        self.width = width
        if "width" in params:
            self.width = params["width"]

        self.image_adapt_option = image_adapt_option
        if "image_adapt_option" in params:
            self.image_adapt_option = params["image_adapt_option"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
