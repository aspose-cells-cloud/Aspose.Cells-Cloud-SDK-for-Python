# coding: utf-8
"""
<copyright company="Aspose" file="ConditionalFormattingValue.py">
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


class ConditionalFormattingValue(object):
    """
               Describes the values of the interpolation points in a gradient scale, dataBar or
    iconSet.
    """

    swagger_types = {
        "is_gte": "bool",
        "type": "str",
        "value": "object",
    }

    attribute_map = {
        "is_gte": "IsGTE",
        "type": "Type",
        "value": "Value",
    }

    @staticmethod
    def get_swagger_types():
        return ConditionalFormattingValue.swagger_types

    @staticmethod
    def get_attribute_map():
        return ConditionalFormattingValue.attribute_map

    def __init__(self, is_gte=None, type=None, value=None, **kw):
        """
        ConditionalFormattingValue - a model defined in Swagger
        """
        self.container = {}
        self.container["is_gte"] = None
        self.container["type"] = None
        self.container["value"] = None
        params = locals()
        self.is_gte = is_gte
        if "is_gte" in params:
            self.is_gte = params["is_gte"]

        self.type = type
        if "type" in params:
            self.type = params["type"]

        self.value = value
        if "value" in params:
            self.value = params["value"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
