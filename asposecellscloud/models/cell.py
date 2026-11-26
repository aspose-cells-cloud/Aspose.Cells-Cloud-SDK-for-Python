# coding: utf-8
"""
<copyright company="Aspose" file="Cell.py">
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


class Cell(LinkElement):
    """
    Encapsulates the object that represents a single Workbook cell.
    """

    swagger_types = {
        "name": "str",
        "row": "int",
        "column": "int",
        "value": "str",
        "type": "str",
        "formula": "str",
        "is_formula": "bool",
        "is_merged": "bool",
        "is_array_header": "bool",
        "is_in_array": "bool",
        "is_error_value": "bool",
        "is_in_table": "bool",
        "is_style_set": "bool",
        "html_string": "str",
        "style": "LinkElement",
        "worksheet": "str",
        "link": "Link",
    }

    attribute_map = {
        "name": "Name",
        "row": "Row",
        "column": "Column",
        "value": "Value",
        "type": "Type",
        "formula": "Formula",
        "is_formula": "IsFormula",
        "is_merged": "IsMerged",
        "is_array_header": "IsArrayHeader",
        "is_in_array": "IsInArray",
        "is_error_value": "IsErrorValue",
        "is_in_table": "IsInTable",
        "is_style_set": "IsStyleSet",
        "html_string": "HtmlString",
        "style": "Style",
        "worksheet": "Worksheet",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return Cell.swagger_types

    @staticmethod
    def get_attribute_map():
        return Cell.attribute_map

    def __init__(
        self,
        name=None,
        row=None,
        column=None,
        value=None,
        type=None,
        formula=None,
        is_formula=None,
        is_merged=None,
        is_array_header=None,
        is_in_array=None,
        is_error_value=None,
        is_in_table=None,
        is_style_set=None,
        html_string=None,
        style=None,
        worksheet=None,
        link=None,
        **kw
    ):
        """
        Cell - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["row"] = None
        self.container["column"] = None
        self.container["value"] = None
        self.container["type"] = None
        self.container["formula"] = None
        self.container["is_formula"] = None
        self.container["is_merged"] = None
        self.container["is_array_header"] = None
        self.container["is_in_array"] = None
        self.container["is_error_value"] = None
        self.container["is_in_table"] = None
        self.container["is_style_set"] = None
        self.container["html_string"] = None
        self.container["style"] = None
        self.container["worksheet"] = None
        self.container["link"] = None
        params = locals()
        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.row = row
        if "row" in params:
            self.row = params["row"]

        self.column = column
        if "column" in params:
            self.column = params["column"]

        self.value = value
        if "value" in params:
            self.value = params["value"]

        self.type = type
        if "type" in params:
            self.type = params["type"]

        self.formula = formula
        if "formula" in params:
            self.formula = params["formula"]

        self.is_formula = is_formula
        if "is_formula" in params:
            self.is_formula = params["is_formula"]

        self.is_merged = is_merged
        if "is_merged" in params:
            self.is_merged = params["is_merged"]

        self.is_array_header = is_array_header
        if "is_array_header" in params:
            self.is_array_header = params["is_array_header"]

        self.is_in_array = is_in_array
        if "is_in_array" in params:
            self.is_in_array = params["is_in_array"]

        self.is_error_value = is_error_value
        if "is_error_value" in params:
            self.is_error_value = params["is_error_value"]

        self.is_in_table = is_in_table
        if "is_in_table" in params:
            self.is_in_table = params["is_in_table"]

        self.is_style_set = is_style_set
        if "is_style_set" in params:
            self.is_style_set = params["is_style_set"]

        self.html_string = html_string
        if "html_string" in params:
            self.html_string = params["html_string"]

        self.style = style
        if "style" in params:
            self.style = params["style"]

        self.worksheet = worksheet
        if "worksheet" in params:
            self.worksheet = params["worksheet"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
