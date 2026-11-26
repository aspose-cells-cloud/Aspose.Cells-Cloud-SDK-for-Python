# coding: utf-8
"""
<copyright company="Aspose" file="MergedCell.py">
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


class MergedCell(LinkElement):
    """
    I'm happy to help! Could you please provide me with the features you would like me to
    summarize for the class?
    """

    swagger_types = {
        "end_column": "int",
        "end_row": "int",
        "start_column": "int",
        "start_row": "int",
        "link": "Link",
    }

    attribute_map = {
        "end_column": "EndColumn",
        "end_row": "EndRow",
        "start_column": "StartColumn",
        "start_row": "StartRow",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return MergedCell.swagger_types

    @staticmethod
    def get_attribute_map():
        return MergedCell.attribute_map

    def __init__(
        self,
        end_column=None,
        end_row=None,
        start_column=None,
        start_row=None,
        link=None,
        **kw
    ):
        """
        MergedCell - a model defined in Swagger
        """
        self.container = {}
        self.container["end_column"] = None
        self.container["end_row"] = None
        self.container["start_column"] = None
        self.container["start_row"] = None
        self.container["link"] = None
        params = locals()
        self.end_column = end_column
        if "end_column" in params:
            self.end_column = params["end_column"]

        self.end_row = end_row
        if "end_row" in params:
            self.end_row = params["end_row"]

        self.start_column = start_column
        if "start_column" in params:
            self.start_column = params["start_column"]

        self.start_row = start_row
        if "start_row" in params:
            self.start_row = params["start_row"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
