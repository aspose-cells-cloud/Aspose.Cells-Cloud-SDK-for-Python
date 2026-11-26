# coding: utf-8
"""
<copyright company="Aspose" file="DataFillValue.py">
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


class DataFillValue(object):
    """
    Represents that the data is populated with the specified value.
    """

    swagger_types = {
        "default_boolean": "bool",
        "default_string": "str",
        "default_number": "int",
        "default_double": "float",
        "default_date": "str",
    }

    attribute_map = {
        "default_boolean": "DefaultBoolean",
        "default_string": "DefaultString",
        "default_number": "DefaultNumber",
        "default_double": "DefaultDouble",
        "default_date": "DefaultDate",
    }

    @staticmethod
    def get_swagger_types():
        return DataFillValue.swagger_types

    @staticmethod
    def get_attribute_map():
        return DataFillValue.attribute_map

    def __init__(
        self,
        default_boolean=None,
        default_string=None,
        default_number=None,
        default_double=None,
        default_date=None,
        **kw
    ):
        """
        DataFillValue - a model defined in Swagger
        """
        self.container = {}
        self.container["default_boolean"] = None
        self.container["default_string"] = None
        self.container["default_number"] = None
        self.container["default_double"] = None
        self.container["default_date"] = None
        params = locals()
        self.default_boolean = default_boolean
        if "default_boolean" in params:
            self.default_boolean = params["default_boolean"]

        self.default_string = default_string
        if "default_string" in params:
            self.default_string = params["default_string"]

        self.default_number = default_number
        if "default_number" in params:
            self.default_number = params["default_number"]

        self.default_double = default_double
        if "default_double" in params:
            self.default_double = params["default_double"]

        self.default_date = default_date
        if "default_date" in params:
            self.default_date = params["default_date"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
