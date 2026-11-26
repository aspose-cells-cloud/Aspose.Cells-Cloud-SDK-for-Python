# coding: utf-8
"""
<copyright company="Aspose" file="AbstractCalculationMonitor.py">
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


class AbstractCalculationMonitor(object):
    """
    Monitor for user to track the progress of formula calculation.
    """

    swagger_types = {
        "original_value": "object",
        "value_changed": "bool",
        "calculated_value": "object",
    }

    attribute_map = {
        "original_value": "OriginalValue",
        "value_changed": "ValueChanged",
        "calculated_value": "CalculatedValue",
    }

    @staticmethod
    def get_swagger_types():
        return AbstractCalculationMonitor.swagger_types

    @staticmethod
    def get_attribute_map():
        return AbstractCalculationMonitor.attribute_map

    def __init__(
        self, original_value=None, value_changed=None, calculated_value=None, **kw
    ):
        """
        AbstractCalculationMonitor - a model defined in Swagger
        """
        self.container = {}
        self.container["original_value"] = None
        self.container["value_changed"] = None
        self.container["calculated_value"] = None
        params = locals()
        self.original_value = original_value
        if "original_value" in params:
            self.original_value = params["original_value"]

        self.value_changed = value_changed
        if "value_changed" in params:
            self.value_changed = params["value_changed"]

        self.calculated_value = calculated_value
        if "calculated_value" in params:
            self.calculated_value = params["calculated_value"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
