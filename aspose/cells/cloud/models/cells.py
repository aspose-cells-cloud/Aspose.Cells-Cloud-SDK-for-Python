# coding: utf-8
"""
<copyright company="Aspose" file="Cells.py">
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
from .link_element import LinkElement


class Cells(LinkElement):
    """
    Encapsulates a collection of cell relevant objects, such as Aspose.Cells.Cell,
    Aspose.Cells.Row, ...etc.
    """

    swagger_types = {
        "max_row": "int",
        "max_column": "int",
        "cell_count": "int",
        "rows": "LinkElement",
        "columns": "LinkElement",
        "cell_list": "list[LinkElement]",
        "link": "Link",
    }

    attribute_map = {
        "max_row": "MaxRow",
        "max_column": "MaxColumn",
        "cell_count": "CellCount",
        "rows": "Rows",
        "columns": "Columns",
        "cell_list": "CellList",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return Cells.swagger_types

    @staticmethod
    def get_attribute_map():
        return Cells.attribute_map

    def __init__(
        self,
        max_row=None,
        max_column=None,
        cell_count=None,
        rows=None,
        columns=None,
        cell_list=None,
        link=None,
        **kw
    ):
        """
        Cells - a model defined in Swagger
        """
        self.container = {}
        self.container["max_row"] = None
        self.container["max_column"] = None
        self.container["cell_count"] = None
        self.container["rows"] = None
        self.container["columns"] = None
        self.container["cell_list"] = None
        self.container["link"] = None
        params = locals()
        self.max_row = max_row
        if "max_row" in params:
            self.max_row = params["max_row"]

        self.max_column = max_column
        if "max_column" in params:
            self.max_column = params["max_column"]

        self.cell_count = cell_count
        if "cell_count" in params:
            self.cell_count = params["cell_count"]

        self.rows = rows
        if "rows" in params:
            self.rows = params["rows"]

        self.columns = columns
        if "columns" in params:
            self.columns = params["columns"]

        self.cell_list = cell_list
        if "cell_list" in params:
            self.cell_list = params["cell_list"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
