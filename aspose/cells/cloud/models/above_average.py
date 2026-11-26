# coding: utf-8
"""
<copyright company="Aspose" file="AboveAverage.py">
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


class AboveAverage(object):
    """
    Describe the AboveAverage conditional formatting rule. This conditional formatting     rule
    highlights cells that are above or below the average for all values     in the range.
    """

    swagger_types = {
        "is_above_average": "bool",
        "is_equal_average": "bool",
        "std_dev": "int",
    }

    attribute_map = {
        "is_above_average": "IsAboveAverage",
        "is_equal_average": "IsEqualAverage",
        "std_dev": "StdDev",
    }

    @staticmethod
    def get_swagger_types():
        return AboveAverage.swagger_types

    @staticmethod
    def get_attribute_map():
        return AboveAverage.attribute_map

    def __init__(
        self, is_above_average=None, is_equal_average=None, std_dev=None, **kw
    ):
        """
        AboveAverage - a model defined in Swagger
        """
        self.container = {}
        self.container["is_above_average"] = None
        self.container["is_equal_average"] = None
        self.container["std_dev"] = None
        params = locals()
        self.is_above_average = is_above_average
        if "is_above_average" in params:
            self.is_above_average = params["is_above_average"]

        self.is_equal_average = is_equal_average
        if "is_equal_average" in params:
            self.is_equal_average = params["is_equal_average"]

        self.std_dev = std_dev
        if "std_dev" in params:
            self.std_dev = params["std_dev"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
