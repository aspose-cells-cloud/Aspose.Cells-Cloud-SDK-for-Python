# coding: utf-8
"""
<copyright company="Aspose" file="CustomParserConfig.py">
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


class CustomParserConfig(object):
    """
    I'm happy to help! Please provide me with the features you would like me to summarize for
    the class.
    """

    swagger_types = {
        "column_index": "int",
        "parse_method": "str",
        "custom_style": "str",
    }

    attribute_map = {
        "column_index": "ColumnIndex",
        "parse_method": "ParseMethod",
        "custom_style": "CustomStyle",
    }

    @staticmethod
    def get_swagger_types():
        return CustomParserConfig.swagger_types

    @staticmethod
    def get_attribute_map():
        return CustomParserConfig.attribute_map

    def __init__(self, column_index=None, parse_method=None, custom_style=None, **kw):
        """
        CustomParserConfig - a model defined in Swagger
        """
        self.container = {}
        self.container["column_index"] = None
        self.container["parse_method"] = None
        self.container["custom_style"] = None
        params = locals()
        self.column_index = column_index
        if "column_index" in params:
            self.column_index = params["column_index"]

        self.parse_method = parse_method
        if "parse_method" in params:
            self.parse_method = params["parse_method"]

        self.custom_style = custom_style
        if "custom_style" in params:
            self.custom_style = params["custom_style"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
