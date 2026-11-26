# coding: utf-8
"""
<copyright company="Aspose" file="Top10Filter.py">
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


class Top10Filter(object):
    """
    Represents the top 10 filter.
    """

    swagger_types = {
        "field_index": "int",
        "criteria": "str",
        "is_percent": "bool",
        "is_top": "bool",
        "items": "int",
    }

    attribute_map = {
        "field_index": "FieldIndex",
        "criteria": "Criteria",
        "is_percent": "IsPercent",
        "is_top": "IsTop",
        "items": "Items",
    }

    @staticmethod
    def get_swagger_types():
        return Top10Filter.swagger_types

    @staticmethod
    def get_attribute_map():
        return Top10Filter.attribute_map

    def __init__(
        self,
        field_index=None,
        criteria=None,
        is_percent=None,
        is_top=None,
        items=None,
        **kw
    ):
        """
        Top10Filter - a model defined in Swagger
        """
        self.container = {}
        self.container["field_index"] = None
        self.container["criteria"] = None
        self.container["is_percent"] = None
        self.container["is_top"] = None
        self.container["items"] = None
        params = locals()
        self.field_index = field_index
        if "field_index" in params:
            self.field_index = params["field_index"]

        self.criteria = criteria
        if "criteria" in params:
            self.criteria = params["criteria"]

        self.is_percent = is_percent
        if "is_percent" in params:
            self.is_percent = params["is_percent"]

        self.is_top = is_top
        if "is_top" in params:
            self.is_top = params["is_top"]

        self.items = items
        if "items" in params:
            self.items = params["items"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
