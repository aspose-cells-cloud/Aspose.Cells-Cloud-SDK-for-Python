# coding: utf-8
"""
<copyright company="Aspose" file="IconFilter.py">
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


class IconFilter(object):
    """
    Represents icon filter.
    """

    swagger_types = {
        "icon_id": "int",
        "icon_set_type": "str",
    }

    attribute_map = {
        "icon_id": "IconId",
        "icon_set_type": "IconSetType",
    }

    @staticmethod
    def get_swagger_types():
        return IconFilter.swagger_types

    @staticmethod
    def get_attribute_map():
        return IconFilter.attribute_map

    def __init__(self, icon_id=None, icon_set_type=None, **kw):
        """
        IconFilter - a model defined in Swagger
        """
        self.container = {}
        self.container["icon_id"] = None
        self.container["icon_set_type"] = None
        params = locals()
        self.icon_id = icon_id
        if "icon_id" in params:
            self.icon_id = params["icon_id"]

        self.icon_set_type = icon_set_type
        if "icon_set_type" in params:
            self.icon_set_type = params["icon_set_type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
