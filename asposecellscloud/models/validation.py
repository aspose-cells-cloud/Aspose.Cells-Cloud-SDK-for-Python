# coding: utf-8
"""
<copyright company="Aspose" file="Validation.py">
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


class Validation(LinkElement):
    """
    Represents data validation.settings.
    """

    swagger_types = {
        "alert_style": "str",
        "area_list": "list[CellArea]",
        "error_message": "str",
        "error_title": "str",
        "formula1": "str",
        "formula2": "str",
        "ignore_blank": "bool",
        "in_cell_drop_down": "bool",
        "input_message": "str",
        "input_title": "str",
        "operator": "str",
        "show_error": "bool",
        "show_input": "bool",
        "type": "str",
        "value1": "str",
        "value2": "str",
        "link": "Link",
    }

    attribute_map = {
        "alert_style": "AlertStyle",
        "area_list": "AreaList",
        "error_message": "ErrorMessage",
        "error_title": "ErrorTitle",
        "formula1": "Formula1",
        "formula2": "Formula2",
        "ignore_blank": "IgnoreBlank",
        "in_cell_drop_down": "InCellDropDown",
        "input_message": "InputMessage",
        "input_title": "InputTitle",
        "operator": "Operator",
        "show_error": "ShowError",
        "show_input": "ShowInput",
        "type": "Type",
        "value1": "Value1",
        "value2": "Value2",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return Validation.swagger_types

    @staticmethod
    def get_attribute_map():
        return Validation.attribute_map

    def __init__(
        self,
        alert_style=None,
        area_list=None,
        error_message=None,
        error_title=None,
        formula1=None,
        formula2=None,
        ignore_blank=None,
        in_cell_drop_down=None,
        input_message=None,
        input_title=None,
        operator=None,
        show_error=None,
        show_input=None,
        type=None,
        value1=None,
        value2=None,
        link=None,
        **kw
    ):
        """
        Validation - a model defined in Swagger
        """
        self.container = {}
        self.container["alert_style"] = None
        self.container["area_list"] = None
        self.container["error_message"] = None
        self.container["error_title"] = None
        self.container["formula1"] = None
        self.container["formula2"] = None
        self.container["ignore_blank"] = None
        self.container["in_cell_drop_down"] = None
        self.container["input_message"] = None
        self.container["input_title"] = None
        self.container["operator"] = None
        self.container["show_error"] = None
        self.container["show_input"] = None
        self.container["type"] = None
        self.container["value1"] = None
        self.container["value2"] = None
        self.container["link"] = None
        params = locals()
        self.alert_style = alert_style
        if "alert_style" in params:
            self.alert_style = params["alert_style"]

        self.area_list = area_list
        if "area_list" in params:
            self.area_list = params["area_list"]

        self.error_message = error_message
        if "error_message" in params:
            self.error_message = params["error_message"]

        self.error_title = error_title
        if "error_title" in params:
            self.error_title = params["error_title"]

        self.formula1 = formula1
        if "formula1" in params:
            self.formula1 = params["formula1"]

        self.formula2 = formula2
        if "formula2" in params:
            self.formula2 = params["formula2"]

        self.ignore_blank = ignore_blank
        if "ignore_blank" in params:
            self.ignore_blank = params["ignore_blank"]

        self.in_cell_drop_down = in_cell_drop_down
        if "in_cell_drop_down" in params:
            self.in_cell_drop_down = params["in_cell_drop_down"]

        self.input_message = input_message
        if "input_message" in params:
            self.input_message = params["input_message"]

        self.input_title = input_title
        if "input_title" in params:
            self.input_title = params["input_title"]

        self.operator = operator
        if "operator" in params:
            self.operator = params["operator"]

        self.show_error = show_error
        if "show_error" in params:
            self.show_error = params["show_error"]

        self.show_input = show_input
        if "show_input" in params:
            self.show_input = params["show_input"]

        self.type = type
        if "type" in params:
            self.type = params["type"]

        self.value1 = value1
        if "value1" in params:
            self.value1 = params["value1"]

        self.value2 = value2
        if "value2" in params:
            self.value2 = params["value2"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
