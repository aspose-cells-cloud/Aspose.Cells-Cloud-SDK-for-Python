# coding: utf-8
"""
<copyright company="Aspose" file="ImportPictureOption.py">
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


class ImportPictureOption(ImportOption):
    """
    Class summary: The features of the topic were explored, discussing its components, patterns,
    and significance.
    """

    swagger_types = {
        "upper_left_row": "int",
        "upper_left_column": "int",
        "lower_right_row": "int",
        "lower_right_column": "int",
        "filename": "str",
        "data": "str",
        "destination_worksheet": "str",
        "is_insert": "bool",
        "import_data_type": "str",
        "data_source": "DataSource",
        "source": "FileSource",
    }

    attribute_map = {
        "upper_left_row": "UpperLeftRow",
        "upper_left_column": "UpperLeftColumn",
        "lower_right_row": "LowerRightRow",
        "lower_right_column": "LowerRightColumn",
        "filename": "Filename",
        "data": "Data",
        "destination_worksheet": "DestinationWorksheet",
        "is_insert": "IsInsert",
        "import_data_type": "ImportDataType",
        "data_source": "DataSource",
        "source": "Source",
    }

    @staticmethod
    def get_swagger_types():
        return ImportPictureOption.swagger_types

    @staticmethod
    def get_attribute_map():
        return ImportPictureOption.attribute_map

    def __init__(
        self,
        upper_left_row=None,
        upper_left_column=None,
        lower_right_row=None,
        lower_right_column=None,
        filename=None,
        data=None,
        destination_worksheet=None,
        is_insert=None,
        import_data_type=None,
        data_source=None,
        source=None,
        **kw
    ):
        """
        ImportPictureOption - a model defined in Swagger
        """
        self.container = {}
        self.container["upper_left_row"] = None
        self.container["upper_left_column"] = None
        self.container["lower_right_row"] = None
        self.container["lower_right_column"] = None
        self.container["filename"] = None
        self.container["data"] = None
        self.container["destination_worksheet"] = None
        self.container["is_insert"] = None
        self.container["import_data_type"] = None
        self.container["data_source"] = None
        self.container["source"] = None
        params = locals()
        self.upper_left_row = upper_left_row
        if "upper_left_row" in params:
            self.upper_left_row = params["upper_left_row"]

        self.upper_left_column = upper_left_column
        if "upper_left_column" in params:
            self.upper_left_column = params["upper_left_column"]

        self.lower_right_row = lower_right_row
        if "lower_right_row" in params:
            self.lower_right_row = params["lower_right_row"]

        self.lower_right_column = lower_right_column
        if "lower_right_column" in params:
            self.lower_right_column = params["lower_right_column"]

        self.filename = filename
        if "filename" in params:
            self.filename = params["filename"]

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
