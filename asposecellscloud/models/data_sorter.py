# coding: utf-8
"""
<copyright company="Aspose" file="DataSorter.py">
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


class DataSorter(object):
    """
    Summary description for DataSorter.
    """

    swagger_types = {
        "case_sensitive": "bool",
        "has_headers": "bool",
        "key_list": "list[SortKey]",
        "sort_left_to_right": "bool",
        "sort_as_number": "bool",
        "keys": "list[DataSorterKey]",
    }

    attribute_map = {
        "case_sensitive": "CaseSensitive",
        "has_headers": "HasHeaders",
        "key_list": "KeyList",
        "sort_left_to_right": "SortLeftToRight",
        "sort_as_number": "SortAsNumber",
        "keys": "Keys",
    }

    @staticmethod
    def get_swagger_types():
        return DataSorter.swagger_types

    @staticmethod
    def get_attribute_map():
        return DataSorter.attribute_map

    def __init__(
        self,
        case_sensitive=None,
        has_headers=None,
        key_list=None,
        sort_left_to_right=None,
        sort_as_number=None,
        keys=None,
        **kw
    ):
        """
        DataSorter - a model defined in Swagger
        """
        self.container = {}
        self.container["case_sensitive"] = None
        self.container["has_headers"] = None
        self.container["key_list"] = None
        self.container["sort_left_to_right"] = None
        self.container["sort_as_number"] = None
        self.container["keys"] = None
        params = locals()
        self.case_sensitive = case_sensitive
        if "case_sensitive" in params:
            self.case_sensitive = params["case_sensitive"]

        self.has_headers = has_headers
        if "has_headers" in params:
            self.has_headers = params["has_headers"]

        self.key_list = key_list
        if "key_list" in params:
            self.key_list = params["key_list"]

        self.sort_left_to_right = sort_left_to_right
        if "sort_left_to_right" in params:
            self.sort_left_to_right = params["sort_left_to_right"]

        self.sort_as_number = sort_as_number
        if "sort_as_number" in params:
            self.sort_as_number = params["sort_as_number"]

        self.keys = keys
        if "keys" in params:
            self.keys = params["keys"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
