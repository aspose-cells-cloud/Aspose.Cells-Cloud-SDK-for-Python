# coding: utf-8
"""
<copyright company="Aspose" file="WriteProtection.py">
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


class WriteProtection(object):
    """
    Specifies write protection settings for a workbook.
    """

    swagger_types = {
        "author": "str",
        "recommend_read_only": "bool",
        "is_write_protected": "bool",
        "password": "str",
    }

    attribute_map = {
        "author": "Author",
        "recommend_read_only": "RecommendReadOnly",
        "is_write_protected": "IsWriteProtected",
        "password": "Password",
    }

    @staticmethod
    def get_swagger_types():
        return WriteProtection.swagger_types

    @staticmethod
    def get_attribute_map():
        return WriteProtection.attribute_map

    def __init__(
        self,
        author=None,
        recommend_read_only=None,
        is_write_protected=None,
        password=None,
        **kw
    ):
        """
        WriteProtection - a model defined in Swagger
        """
        self.container = {}
        self.container["author"] = None
        self.container["recommend_read_only"] = None
        self.container["is_write_protected"] = None
        self.container["password"] = None
        params = locals()
        self.author = author
        if "author" in params:
            self.author = params["author"]

        self.recommend_read_only = recommend_read_only
        if "recommend_read_only" in params:
            self.recommend_read_only = params["recommend_read_only"]

        self.is_write_protected = is_write_protected
        if "is_write_protected" in params:
            self.is_write_protected = params["is_write_protected"]

        self.password = password
        if "password" in params:
            self.password = params["password"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
