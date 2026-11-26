# coding: utf-8
"""
<copyright company="Aspose" file="GlobalizationSettings.py">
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


class GlobalizationSettings(object):
    """
    Represents the globalization settings.
    """

    swagger_types = {
        "chart_settings": "ChartGlobalizationSettings",
        "pivot_settings": "PivotGlobalizationSettings",
        "list_separator": "str",
        "row_separator_of_formula_array": "str",
        "column_separator_of_formula_array": "str",
    }

    attribute_map = {
        "chart_settings": "ChartSettings",
        "pivot_settings": "PivotSettings",
        "list_separator": "ListSeparator",
        "row_separator_of_formula_array": "RowSeparatorOfFormulaArray",
        "column_separator_of_formula_array": "ColumnSeparatorOfFormulaArray",
    }

    @staticmethod
    def get_swagger_types():
        return GlobalizationSettings.swagger_types

    @staticmethod
    def get_attribute_map():
        return GlobalizationSettings.attribute_map

    def __init__(
        self,
        chart_settings=None,
        pivot_settings=None,
        list_separator=None,
        row_separator_of_formula_array=None,
        column_separator_of_formula_array=None,
        **kw
    ):
        """
        GlobalizationSettings - a model defined in Swagger
        """
        self.container = {}
        self.container["chart_settings"] = None
        self.container["pivot_settings"] = None
        self.container["list_separator"] = None
        self.container["row_separator_of_formula_array"] = None
        self.container["column_separator_of_formula_array"] = None
        params = locals()
        self.chart_settings = chart_settings
        if "chart_settings" in params:
            self.chart_settings = params["chart_settings"]

        self.pivot_settings = pivot_settings
        if "pivot_settings" in params:
            self.pivot_settings = params["pivot_settings"]

        self.list_separator = list_separator
        if "list_separator" in params:
            self.list_separator = params["list_separator"]

        self.row_separator_of_formula_array = row_separator_of_formula_array
        if "row_separator_of_formula_array" in params:
            self.row_separator_of_formula_array = params[
                "row_separator_of_formula_array"
            ]

        self.column_separator_of_formula_array = column_separator_of_formula_array
        if "column_separator_of_formula_array" in params:
            self.column_separator_of_formula_array = params[
                "column_separator_of_formula_array"
            ]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
