# coding: utf-8
"""
<copyright company="Aspose" file="DateTimeGroupItem.py">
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
from .multiple_filter import MultipleFilter


class DateTimeGroupItem(MultipleFilter):
    """
    Represents the datetime's group setting.
    """

    swagger_types = {
        "date_time_grouping_type": "str",
        "day": "int",
        "hour": "int",
        "minute": "int",
        "month": "int",
        "second": "int",
        "year": "int",
    }

    attribute_map = {
        "date_time_grouping_type": "DateTimeGroupingType",
        "day": "Day",
        "hour": "Hour",
        "minute": "Minute",
        "month": "Month",
        "second": "Second",
        "year": "Year",
    }

    @staticmethod
    def get_swagger_types():
        return DateTimeGroupItem.swagger_types

    @staticmethod
    def get_attribute_map():
        return DateTimeGroupItem.attribute_map

    def __init__(
        self,
        date_time_grouping_type=None,
        day=None,
        hour=None,
        minute=None,
        month=None,
        second=None,
        year=None,
        **kw
    ):
        """
        DateTimeGroupItem - a model defined in Swagger
        """
        self.container = {}
        self.container["date_time_grouping_type"] = None
        self.container["day"] = None
        self.container["hour"] = None
        self.container["minute"] = None
        self.container["month"] = None
        self.container["second"] = None
        self.container["year"] = None
        params = locals()
        self.date_time_grouping_type = date_time_grouping_type
        if "date_time_grouping_type" in params:
            self.date_time_grouping_type = params["date_time_grouping_type"]

        self.day = day
        if "day" in params:
            self.day = params["day"]

        self.hour = hour
        if "hour" in params:
            self.hour = params["hour"]

        self.minute = minute
        if "minute" in params:
            self.minute = params["minute"]

        self.month = month
        if "month" in params:
            self.month = params["month"]

        self.second = second
        if "second" in params:
            self.second = params["second"]

        self.year = year
        if "year" in params:
            self.year = params["year"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
