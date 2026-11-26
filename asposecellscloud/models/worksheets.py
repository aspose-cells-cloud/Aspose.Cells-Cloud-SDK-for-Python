# coding: utf-8
"""
<copyright company="Aspose" file="Worksheets.py">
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


class Worksheets(LinkElement):
    """
    Encapsulates a collection of  objects.
    """

    swagger_types = {
        "worksheet_list": "list[LinkElement]",
        "link": "Link",
    }

    attribute_map = {
        "worksheet_list": "WorksheetList",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return Worksheets.swagger_types

    @staticmethod
    def get_attribute_map():
        return Worksheets.attribute_map

    def __init__(self, worksheet_list=None, link=None, **kw):
        """
        Worksheets - a model defined in Swagger
        """
        self.container = {}
        self.container["worksheet_list"] = None
        self.container["link"] = None
        params = locals()
        self.worksheet_list = worksheet_list
        if "worksheet_list" in params:
            self.worksheet_list = params["worksheet_list"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
