# coding: utf-8
"""
<copyright company="Aspose" file="ConditionalFormattingIcon.py">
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


class ConditionalFormattingIcon(object):
    """
    Represents  the custom  icon of conditional formatting rule.
    """

    swagger_types = {
        "image_data": "str",
        "index": "int",
        "type": "str",
    }

    attribute_map = {
        "image_data": "ImageData",
        "index": "Index",
        "type": "Type",
    }

    @staticmethod
    def get_swagger_types():
        return ConditionalFormattingIcon.swagger_types

    @staticmethod
    def get_attribute_map():
        return ConditionalFormattingIcon.attribute_map

    def __init__(self, image_data=None, index=None, type=None, **kw):
        """
        ConditionalFormattingIcon - a model defined in Swagger
        """
        self.container = {}
        self.container["image_data"] = None
        self.container["index"] = None
        self.container["type"] = None
        params = locals()
        self.image_data = image_data
        if "image_data" in params:
            self.image_data = params["image_data"]

        self.index = index
        if "index" in params:
            self.index = params["index"]

        self.type = type
        if "type" in params:
            self.type = params["type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
