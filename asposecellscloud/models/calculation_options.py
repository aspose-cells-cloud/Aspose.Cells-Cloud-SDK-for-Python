# coding: utf-8
"""
<copyright company="Aspose" file="CalculationOptions.py">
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


class CalculationOptions(object):
    """
    Represents options for calculation.
    """

    swagger_types = {
        "calc_stack_size": "int",
        "ignore_error": "bool",
        "precision_strategy": "str",
        "recursive": "bool",
        "custom_engine": "AbstractCalculationEngine",
        "calculation_monitor": "AbstractCalculationMonitor",
        "linked_data_sources": "list[Workbook]",
    }

    attribute_map = {
        "calc_stack_size": "CalcStackSize",
        "ignore_error": "IgnoreError",
        "precision_strategy": "PrecisionStrategy",
        "recursive": "Recursive",
        "custom_engine": "CustomEngine",
        "calculation_monitor": "CalculationMonitor",
        "linked_data_sources": "LinkedDataSources",
    }

    @staticmethod
    def get_swagger_types():
        return CalculationOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return CalculationOptions.attribute_map

    def __init__(
        self,
        calc_stack_size=None,
        ignore_error=None,
        precision_strategy=None,
        recursive=None,
        custom_engine=None,
        calculation_monitor=None,
        linked_data_sources=None,
        **kw
    ):
        """
        CalculationOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["calc_stack_size"] = None
        self.container["ignore_error"] = None
        self.container["precision_strategy"] = None
        self.container["recursive"] = None
        self.container["custom_engine"] = None
        self.container["calculation_monitor"] = None
        self.container["linked_data_sources"] = None
        params = locals()
        self.calc_stack_size = calc_stack_size
        if "calc_stack_size" in params:
            self.calc_stack_size = params["calc_stack_size"]

        self.ignore_error = ignore_error
        if "ignore_error" in params:
            self.ignore_error = params["ignore_error"]

        self.precision_strategy = precision_strategy
        if "precision_strategy" in params:
            self.precision_strategy = params["precision_strategy"]

        self.recursive = recursive
        if "recursive" in params:
            self.recursive = params["recursive"]

        self.custom_engine = custom_engine
        if "custom_engine" in params:
            self.custom_engine = params["custom_engine"]

        self.calculation_monitor = calculation_monitor
        if "calculation_monitor" in params:
            self.calculation_monitor = params["calculation_monitor"]

        self.linked_data_sources = linked_data_sources
        if "linked_data_sources" in params:
            self.linked_data_sources = params["linked_data_sources"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
