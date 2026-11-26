# coding: utf-8
"""
<copyright company="Aspose" file="ImportDoubleArrayOption.py">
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
from .import_option import ImportOption


class ImportDoubleArrayOption(ImportOption):
    """
    Class summary: The features include grammar and spell check, word count, readability
    analysis, and style suggestions for improving writing.
    """

    swagger_types = {
        "first_row": "int",
        "first_column": "int",
        "is_vertical": "bool",
        "data": "list[float]",
        "destination_worksheet": "str",
        "is_insert": "bool",
        "import_data_type": "str",
        "data_source": "DataSource",
        "source": "FileSource",
    }

    attribute_map = {
        "first_row": "FirstRow",
        "first_column": "FirstColumn",
        "is_vertical": "IsVertical",
        "data": "Data",
        "destination_worksheet": "DestinationWorksheet",
        "is_insert": "IsInsert",
        "import_data_type": "ImportDataType",
        "data_source": "DataSource",
        "source": "Source",
    }

    @staticmethod
    def get_swagger_types():
        return ImportDoubleArrayOption.swagger_types

    @staticmethod
    def get_attribute_map():
        return ImportDoubleArrayOption.attribute_map

    def __init__(
        self,
        first_row=None,
        first_column=None,
        is_vertical=None,
        data=None,
        destination_worksheet=None,
        is_insert=None,
        import_data_type=None,
        data_source=None,
        source=None,
        **kw
    ):
        """
        ImportDoubleArrayOption - a model defined in Swagger
        """
        self.container = {}
        self.container["first_row"] = None
        self.container["first_column"] = None
        self.container["is_vertical"] = None
        self.container["data"] = None
        self.container["destination_worksheet"] = None
        self.container["is_insert"] = None
        self.container["import_data_type"] = None
        self.container["data_source"] = None
        self.container["source"] = None
        params = locals()
        self.first_row = first_row
        if "first_row" in params:
            self.first_row = params["first_row"]

        self.first_column = first_column
        if "first_column" in params:
            self.first_column = params["first_column"]

        self.is_vertical = is_vertical
        if "is_vertical" in params:
            self.is_vertical = params["is_vertical"]

        self.data = data
        if "data" in params:
            self.data = params["data"]

        self.destination_worksheet = destination_worksheet
        if "destination_worksheet" in params:
            self.destination_worksheet = params["destination_worksheet"]

        self.is_insert = is_insert
        if "is_insert" in params:
            self.is_insert = params["is_insert"]

        self.import_data_type = import_data_type
        if "import_data_type" in params:
            self.import_data_type = params["import_data_type"]

        self.data_source = data_source
        if "data_source" in params:
            self.data_source = params["data_source"]

        self.source = source
        if "source" in params:
            self.source = params["source"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
