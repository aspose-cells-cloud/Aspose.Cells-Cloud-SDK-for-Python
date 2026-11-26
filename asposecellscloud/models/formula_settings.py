# coding: utf-8
"""
<copyright company="Aspose" file="FormulaSettings.py">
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


class FormulaSettings(object):
    """
    Settings of formulas and calculation.
    """

    swagger_types = {
        "calculate_on_open": "bool",
        "calculate_on_save": "bool",
        "force_full_calculation": "bool",
        "calculation_mode": "str",
        "calculation_id": "str",
        "enable_iterative_calculation": "bool",
        "max_iteration": "int",
        "max_change": "float",
        "precision_as_displayed": "bool",
        "enable_calculation_chain": "bool",
        "preserve_padding_spaces": "bool",
    }

    attribute_map = {
        "calculate_on_open": "CalculateOnOpen",
        "calculate_on_save": "CalculateOnSave",
        "force_full_calculation": "ForceFullCalculation",
        "calculation_mode": "CalculationMode",
        "calculation_id": "CalculationId",
        "enable_iterative_calculation": "EnableIterativeCalculation",
        "max_iteration": "MaxIteration",
        "max_change": "MaxChange",
        "precision_as_displayed": "PrecisionAsDisplayed",
        "enable_calculation_chain": "EnableCalculationChain",
        "preserve_padding_spaces": "PreservePaddingSpaces",
    }

    @staticmethod
    def get_swagger_types():
        return FormulaSettings.swagger_types

    @staticmethod
    def get_attribute_map():
        return FormulaSettings.attribute_map

    def __init__(
        self,
        calculate_on_open=None,
        calculate_on_save=None,
        force_full_calculation=None,
        calculation_mode=None,
        calculation_id=None,
        enable_iterative_calculation=None,
        max_iteration=None,
        max_change=None,
        precision_as_displayed=None,
        enable_calculation_chain=None,
        preserve_padding_spaces=None,
        **kw
    ):
        """
        FormulaSettings - a model defined in Swagger
        """
        self.container = {}
        self.container["calculate_on_open"] = None
        self.container["calculate_on_save"] = None
        self.container["force_full_calculation"] = None
        self.container["calculation_mode"] = None
        self.container["calculation_id"] = None
        self.container["enable_iterative_calculation"] = None
        self.container["max_iteration"] = None
        self.container["max_change"] = None
        self.container["precision_as_displayed"] = None
        self.container["enable_calculation_chain"] = None
        self.container["preserve_padding_spaces"] = None
        params = locals()
        self.calculate_on_open = calculate_on_open
        if "calculate_on_open" in params:
            self.calculate_on_open = params["calculate_on_open"]

        self.calculate_on_save = calculate_on_save
        if "calculate_on_save" in params:
            self.calculate_on_save = params["calculate_on_save"]

        self.force_full_calculation = force_full_calculation
        if "force_full_calculation" in params:
            self.force_full_calculation = params["force_full_calculation"]

        self.calculation_mode = calculation_mode
        if "calculation_mode" in params:
            self.calculation_mode = params["calculation_mode"]

        self.calculation_id = calculation_id
        if "calculation_id" in params:
            self.calculation_id = params["calculation_id"]

        self.enable_iterative_calculation = enable_iterative_calculation
        if "enable_iterative_calculation" in params:
            self.enable_iterative_calculation = params["enable_iterative_calculation"]

        self.max_iteration = max_iteration
        if "max_iteration" in params:
            self.max_iteration = params["max_iteration"]

        self.max_change = max_change
        if "max_change" in params:
            self.max_change = params["max_change"]

        self.precision_as_displayed = precision_as_displayed
        if "precision_as_displayed" in params:
            self.precision_as_displayed = params["precision_as_displayed"]

        self.enable_calculation_chain = enable_calculation_chain
        if "enable_calculation_chain" in params:
            self.enable_calculation_chain = params["enable_calculation_chain"]

        self.preserve_padding_spaces = preserve_padding_spaces
        if "preserve_padding_spaces" in params:
            self.preserve_padding_spaces = params["preserve_padding_spaces"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
