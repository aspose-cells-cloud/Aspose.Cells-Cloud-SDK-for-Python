# coding: utf-8
"""
<copyright company="Aspose" file="CopyOptions.py">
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


class CopyOptions(object):
    """
    Represents the copy options.
    """

    swagger_types = {
        "column_character_width": "bool",
        "copy_invalid_formulas_as_values": "bool",
        "copy_names": "bool",
        "extend_to_adjacent_range": "bool",
        "refer_to_destination_sheet": "bool",
        "refer_to_sheet_with_same_name": "bool",
        "copy_theme": "bool",
    }

    attribute_map = {
        "column_character_width": "ColumnCharacterWidth",
        "copy_invalid_formulas_as_values": "CopyInvalidFormulasAsValues",
        "copy_names": "CopyNames",
        "extend_to_adjacent_range": "ExtendToAdjacentRange",
        "refer_to_destination_sheet": "ReferToDestinationSheet",
        "refer_to_sheet_with_same_name": "ReferToSheetWithSameName",
        "copy_theme": "CopyTheme",
    }

    @staticmethod
    def get_swagger_types():
        return CopyOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return CopyOptions.attribute_map

    def __init__(
        self,
        column_character_width=None,
        copy_invalid_formulas_as_values=None,
        copy_names=None,
        extend_to_adjacent_range=None,
        refer_to_destination_sheet=None,
        refer_to_sheet_with_same_name=None,
        copy_theme=None,
        **kw
    ):
        """
        CopyOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["column_character_width"] = None
        self.container["copy_invalid_formulas_as_values"] = None
        self.container["copy_names"] = None
        self.container["extend_to_adjacent_range"] = None
        self.container["refer_to_destination_sheet"] = None
        self.container["refer_to_sheet_with_same_name"] = None
        self.container["copy_theme"] = None
        params = locals()
        self.column_character_width = column_character_width
        if "column_character_width" in params:
            self.column_character_width = params["column_character_width"]

        self.copy_invalid_formulas_as_values = copy_invalid_formulas_as_values
        if "copy_invalid_formulas_as_values" in params:
            self.copy_invalid_formulas_as_values = params[
                "copy_invalid_formulas_as_values"
            ]

        self.copy_names = copy_names
        if "copy_names" in params:
            self.copy_names = params["copy_names"]

        self.extend_to_adjacent_range = extend_to_adjacent_range
        if "extend_to_adjacent_range" in params:
            self.extend_to_adjacent_range = params["extend_to_adjacent_range"]

        self.refer_to_destination_sheet = refer_to_destination_sheet
        if "refer_to_destination_sheet" in params:
            self.refer_to_destination_sheet = params["refer_to_destination_sheet"]

        self.refer_to_sheet_with_same_name = refer_to_sheet_with_same_name
        if "refer_to_sheet_with_same_name" in params:
            self.refer_to_sheet_with_same_name = params["refer_to_sheet_with_same_name"]

        self.copy_theme = copy_theme
        if "copy_theme" in params:
            self.copy_theme = params["copy_theme"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
