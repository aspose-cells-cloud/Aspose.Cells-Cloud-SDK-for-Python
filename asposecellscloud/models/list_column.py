# coding: utf-8
"""
<copyright company="Aspose" file="ListColumn.py">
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


class ListColumn(object):
    """
    Represents a column in a Table.
    """

    swagger_types = {
        "name": "str",
        "range": "Range",
        "totals_calculation": "str",
        "formula": "str",
        "totals_row_label": "str",
    }

    attribute_map = {
        "name": "Name",
        "range": "Range",
        "totals_calculation": "TotalsCalculation",
        "formula": "Formula",
        "totals_row_label": "TotalsRowLabel",
    }

    @staticmethod
    def get_swagger_types():
        return ListColumn.swagger_types

    @staticmethod
    def get_attribute_map():
        return ListColumn.attribute_map

    def __init__(
        self,
        name=None,
        range=None,
        totals_calculation=None,
        formula=None,
        totals_row_label=None,
        **kw
    ):
        """
        ListColumn - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["range"] = None
        self.container["totals_calculation"] = None
        self.container["formula"] = None
        self.container["totals_row_label"] = None
        params = locals()
        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.range = range
        if "range" in params:
            self.range = params["range"]

        self.totals_calculation = totals_calculation
        if "totals_calculation" in params:
            self.totals_calculation = params["totals_calculation"]

        self.formula = formula
        if "formula" in params:
            self.formula = params["formula"]

        self.totals_row_label = totals_row_label
        if "totals_row_label" in params:
            self.totals_row_label = params["totals_row_label"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
