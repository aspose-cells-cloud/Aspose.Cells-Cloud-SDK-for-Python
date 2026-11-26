# coding: utf-8
"""
<copyright company="Aspose" file="TableTotalRequest.py">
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


class TableTotalRequest(object):
    """
    Indicates table total request
    """

    swagger_types = {
        "list_column_index": "int",
        "totals_calculation": "str",
        "custom_formula": "str",
    }

    attribute_map = {
        "list_column_index": "ListColumnIndex",
        "totals_calculation": "TotalsCalculation",
        "custom_formula": "CustomFormula",
    }

    @staticmethod
    def get_swagger_types():
        return TableTotalRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return TableTotalRequest.attribute_map

    def __init__(
        self, list_column_index=None, totals_calculation=None, custom_formula=None, **kw
    ):
        """
        TableTotalRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["list_column_index"] = None
        self.container["totals_calculation"] = None
        self.container["custom_formula"] = None
        params = locals()
        self.list_column_index = list_column_index
        if "list_column_index" in params:
            self.list_column_index = params["list_column_index"]

        self.totals_calculation = totals_calculation
        if "totals_calculation" in params:
            self.totals_calculation = params["totals_calculation"]

        self.custom_formula = custom_formula
        if "custom_formula" in params:
            self.custom_formula = params["custom_formula"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
