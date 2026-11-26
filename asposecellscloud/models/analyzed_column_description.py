# coding: utf-8
"""
<copyright company="Aspose" file="AnalyzedColumnDescription.py">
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


class AnalyzedColumnDescription(object):
    """
    Represents description of analyzed column.
    """

    swagger_types = {
        "index": "int",
        "column_index": "int",
        "title": "str",
        "repetition_rate": "float",
        "column_data_data_type": "str",
        "number_category_type": "str",
        "text_category_type": "str",
        "style_number": "int",
        "column_data_exception_description": "str",
    }

    attribute_map = {
        "index": "Index",
        "column_index": "ColumnIndex",
        "title": "Title",
        "repetition_rate": "RepetitionRate",
        "column_data_data_type": "ColumnDataDataType",
        "number_category_type": "NumberCategoryType",
        "text_category_type": "TextCategoryType",
        "style_number": "StyleNumber",
        "column_data_exception_description": "columnDataExceptionDescription",
    }

    @staticmethod
    def get_swagger_types():
        return AnalyzedColumnDescription.swagger_types

    @staticmethod
    def get_attribute_map():
        return AnalyzedColumnDescription.attribute_map

    def __init__(
        self,
        index=None,
        column_index=None,
        title=None,
        repetition_rate=None,
        column_data_data_type=None,
        number_category_type=None,
        text_category_type=None,
        style_number=None,
        column_data_exception_description=None,
        **kw
    ):
        """
        AnalyzedColumnDescription - a model defined in Swagger
        """
        self.container = {}
        self.container["index"] = None
        self.container["column_index"] = None
        self.container["title"] = None
        self.container["repetition_rate"] = None
        self.container["column_data_data_type"] = None
        self.container["number_category_type"] = None
        self.container["text_category_type"] = None
        self.container["style_number"] = None
        self.container["column_data_exception_description"] = None
        params = locals()
        self.index = index
        if "index" in params:
            self.index = params["index"]

        self.column_index = column_index
        if "column_index" in params:
            self.column_index = params["column_index"]

        self.title = title
        if "title" in params:
            self.title = params["title"]

        self.repetition_rate = repetition_rate
        if "repetition_rate" in params:
            self.repetition_rate = params["repetition_rate"]

        self.column_data_data_type = column_data_data_type
        if "column_data_data_type" in params:
            self.column_data_data_type = params["column_data_data_type"]

        self.number_category_type = number_category_type
        if "number_category_type" in params:
            self.number_category_type = params["number_category_type"]

        self.text_category_type = text_category_type
        if "text_category_type" in params:
            self.text_category_type = params["text_category_type"]

        self.style_number = style_number
        if "style_number" in params:
            self.style_number = params["style_number"]

        self.column_data_exception_description = column_data_exception_description
        if "column_data_exception_description" in params:
            self.column_data_exception_description = params[
                "column_data_exception_description"
            ]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
