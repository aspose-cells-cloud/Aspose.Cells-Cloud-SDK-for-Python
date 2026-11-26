# coding: utf-8
"""
<copyright company="Aspose" file="Validations.py">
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


class Validations(LinkElement):
    """
    Represents data validation collection.
    """

    swagger_types = {
        "count": "int",
        "validation_list": "list[LinkElement]",
        "link": "Link",
    }

    attribute_map = {
        "count": "Count",
        "validation_list": "ValidationList",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return Validations.swagger_types

    @staticmethod
    def get_attribute_map():
        return Validations.attribute_map

    def __init__(self, count=None, validation_list=None, link=None, **kw):
        """
        Validations - a model defined in Swagger
        """
        self.container = {}
        self.container["count"] = None
        self.container["validation_list"] = None
        self.container["link"] = None
        params = locals()
        self.count = count
        if "count" in params:
            self.count = params["count"]

        self.validation_list = validation_list
        if "validation_list" in params:
            self.validation_list = params["validation_list"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
