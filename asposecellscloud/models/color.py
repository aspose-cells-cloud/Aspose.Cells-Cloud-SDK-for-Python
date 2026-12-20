# coding: utf-8
"""
<copyright company="Aspose" file="Color.py">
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


class Color(object):
    """
    Color.
    """

    swagger_types = {
        "a": "int",
        "r": "int",
        "g": "int",
        "b": "int",
    }

    attribute_map = {
        "a": "A",
        "r": "R",
        "g": "G",
        "b": "B",
    }

    @staticmethod
    def get_swagger_types():
        return Color.swagger_types

    @staticmethod
    def get_attribute_map():
        return Color.attribute_map

    def __init__(self, a=None, r=None, g=None, b=None, **kw):
        """
        Color - a model defined in Swagger
        """
        self.container = {}
        self.container["a"] = None
        self.container["r"] = None
        self.container["g"] = None
        self.container["b"] = None
        params = locals()
        self.a = a
        if "a" in params:
            self.a = params["a"]

        self.r = r
        if "r" in params:
            self.r = params["r"]

        self.g = g
        if "g" in params:
            self.g = params["g"]

        self.b = b
        if "b" in params:
            self.b = params["b"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
