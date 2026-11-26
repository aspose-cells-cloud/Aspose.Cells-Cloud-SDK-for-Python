# coding: utf-8
"""
<copyright company="Aspose" file="ImportBatchDataOption.py">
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


class ImportBatchDataOption(ImportOption):
    """
    I'm sorry, but it seems like you haven't provided any features for me to summarize. Could
    you please share the features you'd like me to summarize into a single sentence for your
    class?
    """

    swagger_types = {
        "batch_data": "list[CellValue]",
        "destination_worksheet": "str",
        "is_insert": "bool",
        "import_data_type": "str",
        "data_source": "DataSource",
        "source": "FileSource",
    }

    attribute_map = {
        "batch_data": "BatchData",
        "destination_worksheet": "DestinationWorksheet",
        "is_insert": "IsInsert",
        "import_data_type": "ImportDataType",
        "data_source": "DataSource",
        "source": "Source",
    }

    @staticmethod
    def get_swagger_types():
        return ImportBatchDataOption.swagger_types

    @staticmethod
    def get_attribute_map():
        return ImportBatchDataOption.attribute_map

    def __init__(
        self,
        batch_data=None,
        destination_worksheet=None,
        is_insert=None,
        import_data_type=None,
        data_source=None,
        source=None,
        **kw
    ):
        """
        ImportBatchDataOption - a model defined in Swagger
        """
        self.container = {}
        self.container["batch_data"] = None
        self.container["destination_worksheet"] = None
        self.container["is_insert"] = None
        self.container["import_data_type"] = None
        self.container["data_source"] = None
        self.container["source"] = None
        params = locals()
        self.batch_data = batch_data
        if "batch_data" in params:
            self.batch_data = params["batch_data"]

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
