# coding: utf-8
"""
<copyright company="Aspose" file="SortKey.py">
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


class SortKey(object):
    """
    Represents sort key.
    """

    swagger_types = {
        "key": "int",
        "sort_order": "str",
        "custom_list": "list[str]",
        "order": "str",
        "index": "int",
        "type": "str",
    }

    attribute_map = {
        "key": "Key",
        "sort_order": "SortOrder",
        "custom_list": "CustomList",
        "order": "Order",
        "index": "Index",
        "type": "Type",
    }

    @staticmethod
    def get_swagger_types():
        return SortKey.swagger_types

    @staticmethod
    def get_attribute_map():
        return SortKey.attribute_map

    def __init__(
        self,
        key=None,
        sort_order=None,
        custom_list=None,
        order=None,
        index=None,
        type=None,
        **kw
    ):
        """
        SortKey - a model defined in Swagger
        """
        self.container = {}
        self.container["key"] = None
        self.container["sort_order"] = None
        self.container["custom_list"] = None
        self.container["order"] = None
        self.container["index"] = None
        self.container["type"] = None
        params = locals()
        self.key = key
        if "key" in params:
            self.key = params["key"]

        self.sort_order = sort_order
        if "sort_order" in params:
            self.sort_order = params["sort_order"]

        self.custom_list = custom_list
        if "custom_list" in params:
            self.custom_list = params["custom_list"]

        self.order = order
        if "order" in params:
            self.order = params["order"]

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
