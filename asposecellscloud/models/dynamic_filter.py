# coding: utf-8
"""
<copyright company="Aspose" file="DynamicFilter.py">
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


class DynamicFilter(object):
    """
    Represents the dynamic filter.
    """

    swagger_types = {
        "dynamic_filter_type": "str",
        "max_value": "object",
        "value": "object",
    }

    attribute_map = {
        "dynamic_filter_type": "DynamicFilterType",
        "max_value": "MaxValue",
        "value": "Value",
    }

    @staticmethod
    def get_swagger_types():
        return DynamicFilter.swagger_types

    @staticmethod
    def get_attribute_map():
        return DynamicFilter.attribute_map

    def __init__(self, dynamic_filter_type=None, max_value=None, value=None, **kw):
        """
        DynamicFilter - a model defined in Swagger
        """
        self.container = {}
        self.container["dynamic_filter_type"] = None
        self.container["max_value"] = None
        self.container["value"] = None
        params = locals()
        self.dynamic_filter_type = dynamic_filter_type
        if "dynamic_filter_type" in params:
            self.dynamic_filter_type = params["dynamic_filter_type"]

        self.max_value = max_value
        if "max_value" in params:
            self.max_value = params["max_value"]

        self.value = value
        if "value" in params:
            self.value = params["value"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
