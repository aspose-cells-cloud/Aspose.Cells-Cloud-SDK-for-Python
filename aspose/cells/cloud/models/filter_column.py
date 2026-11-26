# coding: utf-8
"""
<copyright company="Aspose" file="FilterColumn.py">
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


class FilterColumn(object):
    """
               Represents a filter for a single column. The Filter object is a member of the
    Filters collection
    """

    swagger_types = {
        "field_index": "int",
        "filter_type": "str",
        "multiple_filters": "MultipleFilters",
        "color_filter": "ColorFilter",
        "custom_filters": "list[CustomFilter]",
        "dynamic_filter": "DynamicFilter",
        "icon_filter": "IconFilter",
        "top10_filter": "Top10Filter",
        "visibledropdown": "str",
    }

    attribute_map = {
        "field_index": "FieldIndex",
        "filter_type": "FilterType",
        "multiple_filters": "MultipleFilters",
        "color_filter": "ColorFilter",
        "custom_filters": "CustomFilters",
        "dynamic_filter": "DynamicFilter",
        "icon_filter": "IconFilter",
        "top10_filter": "Top10Filter",
        "visibledropdown": "Visibledropdown",
    }

    @staticmethod
    def get_swagger_types():
        return FilterColumn.swagger_types

    @staticmethod
    def get_attribute_map():
        return FilterColumn.attribute_map

    def __init__(
        self,
        field_index=None,
        filter_type=None,
        multiple_filters=None,
        color_filter=None,
        custom_filters=None,
        dynamic_filter=None,
        icon_filter=None,
        top10_filter=None,
        visibledropdown=None,
        **kw
    ):
        """
        FilterColumn - a model defined in Swagger
        """
        self.container = {}
        self.container["field_index"] = None
        self.container["filter_type"] = None
        self.container["multiple_filters"] = None
        self.container["color_filter"] = None
        self.container["custom_filters"] = None
        self.container["dynamic_filter"] = None
        self.container["icon_filter"] = None
        self.container["top10_filter"] = None
        self.container["visibledropdown"] = None
        params = locals()
        self.field_index = field_index
        if "field_index" in params:
            self.field_index = params["field_index"]

        self.filter_type = filter_type
        if "filter_type" in params:
            self.filter_type = params["filter_type"]

        self.multiple_filters = multiple_filters
        if "multiple_filters" in params:
            self.multiple_filters = params["multiple_filters"]

        self.color_filter = color_filter
        if "color_filter" in params:
            self.color_filter = params["color_filter"]

        self.custom_filters = custom_filters
        if "custom_filters" in params:
            self.custom_filters = params["custom_filters"]

        self.dynamic_filter = dynamic_filter
        if "dynamic_filter" in params:
            self.dynamic_filter = params["dynamic_filter"]

        self.icon_filter = icon_filter
        if "icon_filter" in params:
            self.icon_filter = params["icon_filter"]

        self.top10_filter = top10_filter
        if "top10_filter" in params:
            self.top10_filter = params["top10_filter"]

        self.visibledropdown = visibledropdown
        if "visibledropdown" in params:
            self.visibledropdown = params["visibledropdown"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
