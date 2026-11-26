# coding: utf-8
"""
<copyright company="Aspose" file="ScopeOptions.py">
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


class ScopeOptions(object):
    """
    Specifies the range of cells within the worksheet where the spreadsheet operations will be
    performed. This parameter allows users to define the exact area to be processed, ensuring
    that operations are applied only to the designated cells.
    """

    swagger_types = {
        "scope": "str",
        "scope_items": "list[ScopeItem]",
    }

    attribute_map = {
        "scope": "Scope",
        "scope_items": "ScopeItems",
    }

    @staticmethod
    def get_swagger_types():
        return ScopeOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return ScopeOptions.attribute_map

    def __init__(self, scope=None, scope_items=None, **kw):
        """
        ScopeOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["scope"] = None
        self.container["scope_items"] = None
        params = locals()
        self.scope = scope
        if "scope" in params:
            self.scope = params["scope"]

        self.scope_items = scope_items
        if "scope_items" in params:
            self.scope_items = params["scope_items"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
