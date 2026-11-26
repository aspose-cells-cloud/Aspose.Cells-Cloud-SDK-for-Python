# coding: utf-8
"""
<copyright company="Aspose" file="AbstractCalculationEngine.py">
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


class AbstractCalculationEngine(object):
    """
    Represents user's custom calculation engine to extend the default calculation engine of
    Aspose.Cells.
    """

    swagger_types = {
        "is_param_literal_required": "bool",
        "is_param_array_mode_required": "bool",
        "process_built_in_functions": "bool",
    }

    attribute_map = {
        "is_param_literal_required": "IsParamLiteralRequired",
        "is_param_array_mode_required": "IsParamArrayModeRequired",
        "process_built_in_functions": "ProcessBuiltInFunctions",
    }

    @staticmethod
    def get_swagger_types():
        return AbstractCalculationEngine.swagger_types

    @staticmethod
    def get_attribute_map():
        return AbstractCalculationEngine.attribute_map

    def __init__(
        self,
        is_param_literal_required=None,
        is_param_array_mode_required=None,
        process_built_in_functions=None,
        **kw
    ):
        """
        AbstractCalculationEngine - a model defined in Swagger
        """
        self.container = {}
        self.container["is_param_literal_required"] = None
        self.container["is_param_array_mode_required"] = None
        self.container["process_built_in_functions"] = None
        params = locals()
        self.is_param_literal_required = is_param_literal_required
        if "is_param_literal_required" in params:
            self.is_param_literal_required = params["is_param_literal_required"]

        self.is_param_array_mode_required = is_param_array_mode_required
        if "is_param_array_mode_required" in params:
            self.is_param_array_mode_required = params["is_param_array_mode_required"]

        self.process_built_in_functions = process_built_in_functions
        if "process_built_in_functions" in params:
            self.process_built_in_functions = params["process_built_in_functions"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
