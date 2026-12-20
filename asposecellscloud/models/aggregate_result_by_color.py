# coding: utf-8
"""
<copyright company="Aspose" file="AggregateResultByColor.py">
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


class AggregateResultByColor(object):
    """
    Represents the result of an aggregate operation grouped by cell background or font color.
    """

    swagger_types = {
        "aggregate_operation": "str",
        "color_name": "str",
        "count": "int",
        "sum": "float",
        "max_value": "float",
        "min_value": "float",
        "average_value": "float",
    }

    attribute_map = {
        "aggregate_operation": "AggregateOperation",
        "color_name": "ColorName",
        "count": "Count",
        "sum": "Sum",
        "max_value": "MaxValue",
        "min_value": "MinValue",
        "average_value": "AverageValue",
    }

    @staticmethod
    def get_swagger_types():
        return AggregateResultByColor.swagger_types

    @staticmethod
    def get_attribute_map():
        return AggregateResultByColor.attribute_map

    def __init__(
        self,
        aggregate_operation=None,
        color_name=None,
        count=None,
        sum=None,
        max_value=None,
        min_value=None,
        average_value=None,
        **kw
    ):
        """
        AggregateResultByColor - a model defined in Swagger
        """
        self.container = {}
        self.container["aggregate_operation"] = None
        self.container["color_name"] = None
        self.container["count"] = None
        self.container["sum"] = None
        self.container["max_value"] = None
        self.container["min_value"] = None
        self.container["average_value"] = None
        params = locals()
        self.aggregate_operation = aggregate_operation
        if "aggregate_operation" in params:
            self.aggregate_operation = params["aggregate_operation"]

        self.color_name = color_name
        if "color_name" in params:
            self.color_name = params["color_name"]

        self.count = count
        if "count" in params:
            self.count = params["count"]

        self.sum = sum
        if "sum" in params:
            self.sum = params["sum"]

        self.max_value = max_value
        if "max_value" in params:
            self.max_value = params["max_value"]

        self.min_value = min_value
        if "min_value" in params:
            self.min_value = params["min_value"]

        self.average_value = average_value
        if "average_value" in params:
            self.average_value = params["average_value"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
