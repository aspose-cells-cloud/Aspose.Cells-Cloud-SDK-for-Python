# coding: utf-8
"""
<copyright company="Aspose" file="MultipleFilters.py">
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


class MultipleFilters(object):
    """
    Represents the multiple filter collection.
    """

    swagger_types = {
        "match_blank": "bool",
        "multiple_filter_list": "list[MultipleFilter]",
    }

    attribute_map = {
        "match_blank": "MatchBlank",
        "multiple_filter_list": "MultipleFilterList",
    }

    @staticmethod
    def get_swagger_types():
        return MultipleFilters.swagger_types

    @staticmethod
    def get_attribute_map():
        return MultipleFilters.attribute_map

    def __init__(self, match_blank=None, multiple_filter_list=None, **kw):
        """
        MultipleFilters - a model defined in Swagger
        """
        self.container = {}
        self.container["match_blank"] = None
        self.container["multiple_filter_list"] = None
        params = locals()
        self.match_blank = match_blank
        if "match_blank" in params:
            self.match_blank = params["match_blank"]

        self.multiple_filter_list = multiple_filter_list
        if "multiple_filter_list" in params:
            self.multiple_filter_list = params["multiple_filter_list"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
