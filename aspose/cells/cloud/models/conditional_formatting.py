# coding: utf-8
"""
<copyright company="Aspose" file="ConditionalFormatting.py">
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


class ConditionalFormatting(LinkElement):
    """
    I'm here to help! Please provide me with the features that need to be summarized.
    """

    swagger_types = {
        "sqref": "str",
        "format_conditions": "list[FormatCondition]",
        "link": "Link",
    }

    attribute_map = {
        "sqref": "sqref",
        "format_conditions": "FormatConditions",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return ConditionalFormatting.swagger_types

    @staticmethod
    def get_attribute_map():
        return ConditionalFormatting.attribute_map

    def __init__(self, sqref=None, format_conditions=None, link=None, **kw):
        """
        ConditionalFormatting - a model defined in Swagger
        """
        self.container = {}
        self.container["sqref"] = None
        self.container["format_conditions"] = None
        self.container["link"] = None
        params = locals()
        self.sqref = sqref
        if "sqref" in params:
            self.sqref = params["sqref"]

        self.format_conditions = format_conditions
        if "format_conditions" in params:
            self.format_conditions = params["format_conditions"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
