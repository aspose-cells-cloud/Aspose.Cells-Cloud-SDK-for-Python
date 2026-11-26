# coding: utf-8
"""
<copyright company="Aspose" file="AutoShapes.py">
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


class AutoShapes(LinkElement):
    """
    Sure! Just provide me with the features you would like me to summarize into one sentence.
    """

    swagger_types = {
        "auto_shape_list": "list[LinkElement]",
        "link": "Link",
    }

    attribute_map = {
        "auto_shape_list": "AutoShapeList",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return AutoShapes.swagger_types

    @staticmethod
    def get_attribute_map():
        return AutoShapes.attribute_map

    def __init__(self, auto_shape_list=None, link=None, **kw):
        """
        AutoShapes - a model defined in Swagger
        """
        self.container = {}
        self.container["auto_shape_list"] = None
        self.container["link"] = None
        params = locals()
        self.auto_shape_list = auto_shape_list
        if "auto_shape_list" in params:
            self.auto_shape_list = params["auto_shape_list"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
