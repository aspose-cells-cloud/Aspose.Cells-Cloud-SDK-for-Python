# coding: utf-8
"""
<copyright company="Aspose" file="ImportCSVDataOption.py">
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


class ImportCSVDataOption(ImportOption):
    """
    I'm happy to help! Could you please provide me with the features you would like me to
    summarize into a class summary?
    """

    swagger_types = {
        "separator_string": "str",
        "convert_numeric_data": "bool",
        "first_row": "int",
        "first_column": "int",
        "source_file": "str",
        "custom_parsers": "list[CustomParserConfig]",
        "destination_worksheet": "str",
        "is_insert": "bool",
        "import_data_type": "str",
        "data_source": "DataSource",
        "source": "FileSource",
    }

    attribute_map = {
        "separator_string": "SeparatorString",
        "convert_numeric_data": "ConvertNumericData",
        "first_row": "FirstRow",
        "first_column": "FirstColumn",
        "source_file": "SourceFile",
        "custom_parsers": "CustomParsers",
        "destination_worksheet": "DestinationWorksheet",
        "is_insert": "IsInsert",
        "import_data_type": "ImportDataType",
        "data_source": "DataSource",
        "source": "Source",
    }

    @staticmethod
    def get_swagger_types():
        return ImportCSVDataOption.swagger_types

    @staticmethod
    def get_attribute_map():
        return ImportCSVDataOption.attribute_map

    def __init__(
        self,
        separator_string=None,
        convert_numeric_data=None,
        first_row=None,
        first_column=None,
        source_file=None,
        custom_parsers=None,
        destination_worksheet=None,
        is_insert=None,
        import_data_type=None,
        data_source=None,
        source=None,
        **kw
    ):
        """
        ImportCSVDataOption - a model defined in Swagger
        """
        self.container = {}
        self.container["separator_string"] = None
        self.container["convert_numeric_data"] = None
        self.container["first_row"] = None
        self.container["first_column"] = None
        self.container["source_file"] = None
        self.container["custom_parsers"] = None
        self.container["destination_worksheet"] = None
        self.container["is_insert"] = None
        self.container["import_data_type"] = None
        self.container["data_source"] = None
        self.container["source"] = None
        params = locals()
        self.separator_string = separator_string
        if "separator_string" in params:
            self.separator_string = params["separator_string"]

        self.convert_numeric_data = convert_numeric_data
        if "convert_numeric_data" in params:
            self.convert_numeric_data = params["convert_numeric_data"]

        self.first_row = first_row
        if "first_row" in params:
            self.first_row = params["first_row"]

        self.first_column = first_column
        if "first_column" in params:
            self.first_column = params["first_column"]

        self.source_file = source_file
        if "source_file" in params:
            self.source_file = params["source_file"]

        self.custom_parsers = custom_parsers
        if "custom_parsers" in params:
            self.custom_parsers = params["custom_parsers"]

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
