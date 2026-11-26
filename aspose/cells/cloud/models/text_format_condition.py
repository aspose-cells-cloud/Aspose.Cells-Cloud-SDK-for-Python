# coding: utf-8
"""
<copyright company="Aspose" file="TextFormatCondition.py">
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
from .formula_format_condition import FormulaFormatCondition


class TextFormatCondition(FormulaFormatCondition):
    """
    Represents text format condition.
    """

    swagger_types = {
        "text": "str",
        "formula1": "str",
        "formula2": "str",
        "operator": "str",
    }

    attribute_map = {
        "text": "Text",
        "formula1": "Formula1",
        "formula2": "Formula2",
        "operator": "Operator",
    }

    @staticmethod
    def get_swagger_types():
        return TextFormatCondition.swagger_types

    @staticmethod
    def get_attribute_map():
        return TextFormatCondition.attribute_map

    def __init__(self, text=None, formula1=None, formula2=None, operator=None, **kw):
        """
        TextFormatCondition - a model defined in Swagger
        """
        self.container = {}
        self.container["text"] = None
        self.container["formula1"] = None
        self.container["formula2"] = None
        self.container["operator"] = None
        params = locals()
        self.text = text
        if "text" in params:
            self.text = params["text"]

        self.formula1 = formula1
        if "formula1" in params:
            self.formula1 = params["formula1"]

        self.formula2 = formula2
        if "formula2" in params:
            self.formula2 = params["formula2"]

        self.operator = operator
        if "operator" in params:
            self.operator = params["operator"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
