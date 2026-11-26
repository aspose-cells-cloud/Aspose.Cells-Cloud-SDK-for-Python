# coding: utf-8
"""
<copyright company="Aspose" file="ListObject.py">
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


class ListObject(LinkElement):
    """
    Represents a list object on a worksheet.            The ListObject object is a member of the
    ListObjects collection.             The ListObjects collection contains all the list objects
    on a worksheet.
    """

    swagger_types = {
        "auto_filter": "AutoFilter",
        "display_name": "str",
        "start_column": "int",
        "start_row": "int",
        "end_column": "int",
        "end_row": "int",
        "list_columns": "list[ListColumn]",
        "show_header_row": "bool",
        "show_table_style_column_stripes": "bool",
        "show_table_style_first_column": "bool",
        "show_table_style_last_column": "bool",
        "show_table_style_row_stripes": "bool",
        "show_totals": "bool",
        "table_style_name": "str",
        "table_style_type": "str",
        "data_range": "Range",
        "data_source_type": "str",
        "comment": "str",
        "xml_map": "XmlMap",
        "alternative_text": "str",
        "alternative_description": "str",
        "link": "Link",
    }

    attribute_map = {
        "auto_filter": "AutoFilter",
        "display_name": "DisplayName",
        "start_column": "StartColumn",
        "start_row": "StartRow",
        "end_column": "EndColumn",
        "end_row": "EndRow",
        "list_columns": "ListColumns",
        "show_header_row": "ShowHeaderRow",
        "show_table_style_column_stripes": "ShowTableStyleColumnStripes",
        "show_table_style_first_column": "ShowTableStyleFirstColumn",
        "show_table_style_last_column": "ShowTableStyleLastColumn",
        "show_table_style_row_stripes": "ShowTableStyleRowStripes",
        "show_totals": "ShowTotals",
        "table_style_name": "TableStyleName",
        "table_style_type": "TableStyleType",
        "data_range": "DataRange",
        "data_source_type": "DataSourceType",
        "comment": "Comment",
        "xml_map": "XmlMap",
        "alternative_text": "AlternativeText",
        "alternative_description": "AlternativeDescription",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return ListObject.swagger_types

    @staticmethod
    def get_attribute_map():
        return ListObject.attribute_map

    def __init__(
        self,
        auto_filter=None,
        display_name=None,
        start_column=None,
        start_row=None,
        end_column=None,
        end_row=None,
        list_columns=None,
        show_header_row=None,
        show_table_style_column_stripes=None,
        show_table_style_first_column=None,
        show_table_style_last_column=None,
        show_table_style_row_stripes=None,
        show_totals=None,
        table_style_name=None,
        table_style_type=None,
        data_range=None,
        data_source_type=None,
        comment=None,
        xml_map=None,
        alternative_text=None,
        alternative_description=None,
        link=None,
        **kw
    ):
        """
        ListObject - a model defined in Swagger
        """
        self.container = {}
        self.container["auto_filter"] = None
        self.container["display_name"] = None
        self.container["start_column"] = None
        self.container["start_row"] = None
        self.container["end_column"] = None
        self.container["end_row"] = None
        self.container["list_columns"] = None
        self.container["show_header_row"] = None
        self.container["show_table_style_column_stripes"] = None
        self.container["show_table_style_first_column"] = None
        self.container["show_table_style_last_column"] = None
        self.container["show_table_style_row_stripes"] = None
        self.container["show_totals"] = None
        self.container["table_style_name"] = None
        self.container["table_style_type"] = None
        self.container["data_range"] = None
        self.container["data_source_type"] = None
        self.container["comment"] = None
        self.container["xml_map"] = None
        self.container["alternative_text"] = None
        self.container["alternative_description"] = None
        self.container["link"] = None
        params = locals()
        self.auto_filter = auto_filter
        if "auto_filter" in params:
            self.auto_filter = params["auto_filter"]

        self.display_name = display_name
        if "display_name" in params:
            self.display_name = params["display_name"]

        self.start_column = start_column
        if "start_column" in params:
            self.start_column = params["start_column"]

        self.start_row = start_row
        if "start_row" in params:
            self.start_row = params["start_row"]

        self.end_column = end_column
        if "end_column" in params:
            self.end_column = params["end_column"]

        self.end_row = end_row
        if "end_row" in params:
            self.end_row = params["end_row"]

        self.list_columns = list_columns
        if "list_columns" in params:
            self.list_columns = params["list_columns"]

        self.show_header_row = show_header_row
        if "show_header_row" in params:
            self.show_header_row = params["show_header_row"]

        self.show_table_style_column_stripes = show_table_style_column_stripes
        if "show_table_style_column_stripes" in params:
            self.show_table_style_column_stripes = params[
                "show_table_style_column_stripes"
            ]

        self.show_table_style_first_column = show_table_style_first_column
        if "show_table_style_first_column" in params:
            self.show_table_style_first_column = params["show_table_style_first_column"]

        self.show_table_style_last_column = show_table_style_last_column
        if "show_table_style_last_column" in params:
            self.show_table_style_last_column = params["show_table_style_last_column"]

        self.show_table_style_row_stripes = show_table_style_row_stripes
        if "show_table_style_row_stripes" in params:
            self.show_table_style_row_stripes = params["show_table_style_row_stripes"]

        self.show_totals = show_totals
        if "show_totals" in params:
            self.show_totals = params["show_totals"]

        self.table_style_name = table_style_name
        if "table_style_name" in params:
            self.table_style_name = params["table_style_name"]

        self.table_style_type = table_style_type
        if "table_style_type" in params:
            self.table_style_type = params["table_style_type"]

        self.data_range = data_range
        if "data_range" in params:
            self.data_range = params["data_range"]

        self.data_source_type = data_source_type
        if "data_source_type" in params:
            self.data_source_type = params["data_source_type"]

        self.comment = comment
        if "comment" in params:
            self.comment = params["comment"]

        self.xml_map = xml_map
        if "xml_map" in params:
            self.xml_map = params["xml_map"]

        self.alternative_text = alternative_text
        if "alternative_text" in params:
            self.alternative_text = params["alternative_text"]

        self.alternative_description = alternative_description
        if "alternative_description" in params:
            self.alternative_description = params["alternative_description"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
