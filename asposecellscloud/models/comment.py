# coding: utf-8
"""
<copyright company="Aspose" file="Comment.py">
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


class Comment(LinkElement):
    """
    Encapsulates the object that represents a cell comment.
    """

    swagger_types = {
        "cell_name": "str",
        "author": "str",
        "html_note": "str",
        "note": "str",
        "auto_size": "bool",
        "is_visible": "bool",
        "width": "int",
        "height": "int",
        "text_horizontal_alignment": "str",
        "text_orientation_type": "str",
        "text_vertical_alignment": "str",
        "link": "Link",
    }

    attribute_map = {
        "cell_name": "CellName",
        "author": "Author",
        "html_note": "HtmlNote",
        "note": "Note",
        "auto_size": "AutoSize",
        "is_visible": "IsVisible",
        "width": "Width",
        "height": "Height",
        "text_horizontal_alignment": "TextHorizontalAlignment",
        "text_orientation_type": "TextOrientationType",
        "text_vertical_alignment": "TextVerticalAlignment",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return Comment.swagger_types

    @staticmethod
    def get_attribute_map():
        return Comment.attribute_map

    def __init__(
        self,
        cell_name=None,
        author=None,
        html_note=None,
        note=None,
        auto_size=None,
        is_visible=None,
        width=None,
        height=None,
        text_horizontal_alignment=None,
        text_orientation_type=None,
        text_vertical_alignment=None,
        link=None,
        **kw
    ):
        """
        Comment - a model defined in Swagger
        """
        self.container = {}
        self.container["cell_name"] = None
        self.container["author"] = None
        self.container["html_note"] = None
        self.container["note"] = None
        self.container["auto_size"] = None
        self.container["is_visible"] = None
        self.container["width"] = None
        self.container["height"] = None
        self.container["text_horizontal_alignment"] = None
        self.container["text_orientation_type"] = None
        self.container["text_vertical_alignment"] = None
        self.container["link"] = None
        params = locals()
        self.cell_name = cell_name
        if "cell_name" in params:
            self.cell_name = params["cell_name"]

        self.author = author
        if "author" in params:
            self.author = params["author"]

        self.html_note = html_note
        if "html_note" in params:
            self.html_note = params["html_note"]

        self.note = note
        if "note" in params:
            self.note = params["note"]

        self.auto_size = auto_size
        if "auto_size" in params:
            self.auto_size = params["auto_size"]

        self.is_visible = is_visible
        if "is_visible" in params:
            self.is_visible = params["is_visible"]

        self.width = width
        if "width" in params:
            self.width = params["width"]

        self.height = height
        if "height" in params:
            self.height = params["height"]

        self.text_horizontal_alignment = text_horizontal_alignment
        if "text_horizontal_alignment" in params:
            self.text_horizontal_alignment = params["text_horizontal_alignment"]

        self.text_orientation_type = text_orientation_type
        if "text_orientation_type" in params:
            self.text_orientation_type = params["text_orientation_type"]

        self.text_vertical_alignment = text_vertical_alignment
        if "text_vertical_alignment" in params:
            self.text_vertical_alignment = params["text_vertical_alignment"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
