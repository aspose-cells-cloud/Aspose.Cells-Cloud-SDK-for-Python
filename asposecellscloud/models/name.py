# coding: utf-8
"""
<copyright company="Aspose" file="Name.py">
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


class Name(LinkElement):
    """
    Represents a defined name for a range of cells.
    """

    swagger_types = {
        "comment": "str",
        "worksheet_index": "int",
        "is_referred": "bool",
        "is_visible": "bool",
        "r1_c1_refers_to": "str",
        "refers_to": "str",
        "text": "str",
        "link": "Link",
    }

    attribute_map = {
        "comment": "Comment",
        "worksheet_index": "WorksheetIndex",
        "is_referred": "IsReferred",
        "is_visible": "IsVisible",
        "r1_c1_refers_to": "R1C1RefersTo",
        "refers_to": "RefersTo",
        "text": "Text",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return Name.swagger_types

    @staticmethod
    def get_attribute_map():
        return Name.attribute_map

    def __init__(
        self,
        comment=None,
        worksheet_index=None,
        is_referred=None,
        is_visible=None,
        r1_c1_refers_to=None,
        refers_to=None,
        text=None,
        link=None,
        **kw
    ):
        """
        Name - a model defined in Swagger
        """
        self.container = {}
        self.container["comment"] = None
        self.container["worksheet_index"] = None
        self.container["is_referred"] = None
        self.container["is_visible"] = None
        self.container["r1_c1_refers_to"] = None
        self.container["refers_to"] = None
        self.container["text"] = None
        self.container["link"] = None
        params = locals()
        self.comment = comment
        if "comment" in params:
            self.comment = params["comment"]

        self.worksheet_index = worksheet_index
        if "worksheet_index" in params:
            self.worksheet_index = params["worksheet_index"]

        self.is_referred = is_referred
        if "is_referred" in params:
            self.is_referred = params["is_referred"]

        self.is_visible = is_visible
        if "is_visible" in params:
            self.is_visible = params["is_visible"]

        self.r1_c1_refers_to = r1_c1_refers_to
        if "r1_c1_refers_to" in params:
            self.r1_c1_refers_to = params["r1_c1_refers_to"]

        self.refers_to = refers_to
        if "refers_to" in params:
            self.refers_to = params["refers_to"]

        self.text = text
        if "text" in params:
            self.text = params["text"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
