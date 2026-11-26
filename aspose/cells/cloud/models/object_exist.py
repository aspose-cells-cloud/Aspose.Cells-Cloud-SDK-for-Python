# coding: utf-8
"""
<copyright company="Aspose" file="ObjectExist.py">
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


class ObjectExist(object):
    """
    Object exists
    """

    swagger_types = {
        "exists": "bool",
        "is_folder": "bool",
    }

    attribute_map = {
        "exists": "Exists",
        "is_folder": "IsFolder",
    }

    @staticmethod
    def get_swagger_types():
        return ObjectExist.swagger_types

    @staticmethod
    def get_attribute_map():
        return ObjectExist.attribute_map

    def __init__(self, exists=None, is_folder=None, **kw):
        """
        ObjectExist - a model defined in Swagger
        """
        self.container = {}
        self.container["exists"] = None
        self.container["is_folder"] = None
        params = locals()
        self.exists = exists
        if "exists" in params:
            self.exists = params["exists"]

        self.is_folder = is_folder
        if "is_folder" in params:
            self.is_folder = params["is_folder"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
