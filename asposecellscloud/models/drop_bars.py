# coding: utf-8
"""
<copyright company="Aspose" file="DropBars.py">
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


class DropBars(LinkElement):
    """
    Represents the up/down bars in a chart.
    """

    swagger_types = {
        "area": "Area",
        "border": "Line",
        "link": "Link",
    }

    attribute_map = {
        "area": "Area",
        "border": "Border",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return DropBars.swagger_types

    @staticmethod
    def get_attribute_map():
        return DropBars.attribute_map

    def __init__(self, area=None, border=None, link=None, **kw):
        """
        DropBars - a model defined in Swagger
        """
        self.container = {}
        self.container["area"] = None
        self.container["border"] = None
        self.container["link"] = None
        params = locals()
        self.area = area
        if "area" in params:
            self.area = params["area"]

        self.border = border
        if "border" in params:
            self.border = params["border"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
