# coding: utf-8
"""
<copyright company="Aspose" file="Top10.py">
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


class Top10(object):
    """
    Describe the Top10 conditional formatting rule. This conditional formatting     rule
    highlights cells whose values fall in the top N or bottom N bracket,     as specified.
    """

    swagger_types = {
        "is_bottom": "bool",
        "is_percent": "bool",
        "rank": "int",
    }

    attribute_map = {
        "is_bottom": "IsBottom",
        "is_percent": "IsPercent",
        "rank": "Rank",
    }

    @staticmethod
    def get_swagger_types():
        return Top10.swagger_types

    @staticmethod
    def get_attribute_map():
        return Top10.attribute_map

    def __init__(self, is_bottom=None, is_percent=None, rank=None, **kw):
        """
        Top10 - a model defined in Swagger
        """
        self.container = {}
        self.container["is_bottom"] = None
        self.container["is_percent"] = None
        self.container["rank"] = None
        params = locals()
        self.is_bottom = is_bottom
        if "is_bottom" in params:
            self.is_bottom = params["is_bottom"]

        self.is_percent = is_percent
        if "is_percent" in params:
            self.is_percent = params["is_percent"]

        self.rank = rank
        if "rank" in params:
            self.rank = params["rank"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
