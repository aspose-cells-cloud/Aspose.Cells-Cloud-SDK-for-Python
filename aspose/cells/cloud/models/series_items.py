# coding: utf-8
"""
<copyright company="Aspose" file="SeriesItems.py">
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
from .link_element import LinkElement


class SeriesItems(LinkElement):
    """
    Class Summary:              - Features: Active class participation, group projects, quizzes,
    and final exam.
    """

    swagger_types = {
        "category_data": "str",
        "is_color_varied": "bool",
        "second_catergory_data": "str",
        "series_list": "list[Series]",
        "link": "Link",
    }

    attribute_map = {
        "category_data": "CategoryData",
        "is_color_varied": "IsColorVaried",
        "second_catergory_data": "SecondCatergoryData",
        "series_list": "SeriesList",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return SeriesItems.swagger_types

    @staticmethod
    def get_attribute_map():
        return SeriesItems.attribute_map

    def __init__(
        self,
        category_data=None,
        is_color_varied=None,
        second_catergory_data=None,
        series_list=None,
        link=None,
        **kw
    ):
        """
        SeriesItems - a model defined in Swagger
        """
        self.container = {}
        self.container["category_data"] = None
        self.container["is_color_varied"] = None
        self.container["second_catergory_data"] = None
        self.container["series_list"] = None
        self.container["link"] = None
        params = locals()
        self.category_data = category_data
        if "category_data" in params:
            self.category_data = params["category_data"]

        self.is_color_varied = is_color_varied
        if "is_color_varied" in params:
            self.is_color_varied = params["is_color_varied"]

        self.second_catergory_data = second_catergory_data
        if "second_catergory_data" in params:
            self.second_catergory_data = params["second_catergory_data"]

        self.series_list = series_list
        if "series_list" in params:
            self.series_list = params["series_list"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
