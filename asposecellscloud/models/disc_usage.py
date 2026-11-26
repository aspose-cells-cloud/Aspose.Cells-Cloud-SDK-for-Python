# coding: utf-8
"""
<copyright company="Aspose" file="DiscUsage.py">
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


class DiscUsage(object):
    """
    Class for disc space information.
    """

    swagger_types = {
        "used_size": "int",
        "total_size": "int",
    }

    attribute_map = {
        "used_size": "UsedSize",
        "total_size": "TotalSize",
    }

    @staticmethod
    def get_swagger_types():
        return DiscUsage.swagger_types

    @staticmethod
    def get_attribute_map():
        return DiscUsage.attribute_map

    def __init__(self, used_size=None, total_size=None, **kw):
        """
        DiscUsage - a model defined in Swagger
        """
        self.container = {}
        self.container["used_size"] = None
        self.container["total_size"] = None
        params = locals()
        self.used_size = used_size
        if "used_size" in params:
            self.used_size = params["used_size"]

        self.total_size = total_size
        if "total_size" in params:
            self.total_size = params["total_size"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
