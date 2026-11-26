# coding: utf-8
"""
<copyright company="Aspose" file="FontSetting.py">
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


class FontSetting(object):
    """
    Represents a range of characters within the cell text.
    """

    swagger_types = {
        "font": "Font",
        "length": "int",
        "start_index": "int",
        "text_options": "TextOptions",
        "type": "str",
    }

    attribute_map = {
        "font": "Font",
        "length": "Length",
        "start_index": "StartIndex",
        "text_options": "TextOptions",
        "type": "Type",
    }

    @staticmethod
    def get_swagger_types():
        return FontSetting.swagger_types

    @staticmethod
    def get_attribute_map():
        return FontSetting.attribute_map

    def __init__(
        self,
        font=None,
        length=None,
        start_index=None,
        text_options=None,
        type=None,
        **kw
    ):
        """
        FontSetting - a model defined in Swagger
        """
        self.container = {}
        self.container["font"] = None
        self.container["length"] = None
        self.container["start_index"] = None
        self.container["text_options"] = None
        self.container["type"] = None
        params = locals()
        self.font = font
        if "font" in params:
            self.font = params["font"]

        self.length = length
        if "length" in params:
            self.length = params["length"]

        self.start_index = start_index
        if "start_index" in params:
            self.start_index = params["start_index"]

        self.text_options = text_options
        if "text_options" in params:
            self.text_options = params["text_options"]

        self.type = type
        if "type" in params:
            self.type = params["type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
