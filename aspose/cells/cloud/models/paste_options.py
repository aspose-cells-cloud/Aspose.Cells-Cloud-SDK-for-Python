# coding: utf-8
"""
<copyright company="Aspose" file="PasteOptions.py">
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


class PasteOptions(object):
    """
    Represents the paste special options.
    """

    swagger_types = {
        "only_visible_cells": "bool",
        "paste_type": "str",
        "skip_blanks": "bool",
        "transpose": "bool",
    }

    attribute_map = {
        "only_visible_cells": "OnlyVisibleCells",
        "paste_type": "PasteType",
        "skip_blanks": "SkipBlanks",
        "transpose": "Transpose",
    }

    @staticmethod
    def get_swagger_types():
        return PasteOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return PasteOptions.attribute_map

    def __init__(
        self,
        only_visible_cells=None,
        paste_type=None,
        skip_blanks=None,
        transpose=None,
        **kw
    ):
        """
        PasteOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["only_visible_cells"] = None
        self.container["paste_type"] = None
        self.container["skip_blanks"] = None
        self.container["transpose"] = None
        params = locals()
        self.only_visible_cells = only_visible_cells
        if "only_visible_cells" in params:
            self.only_visible_cells = params["only_visible_cells"]

        self.paste_type = paste_type
        if "paste_type" in params:
            self.paste_type = params["paste_type"]

        self.skip_blanks = skip_blanks
        if "skip_blanks" in params:
            self.skip_blanks = params["skip_blanks"]

        self.transpose = transpose
        if "transpose" in params:
            self.transpose = params["transpose"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
