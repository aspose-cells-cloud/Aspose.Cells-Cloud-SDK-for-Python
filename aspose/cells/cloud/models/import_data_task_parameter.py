# coding: utf-8
"""
<copyright company="Aspose" file="ImportDataTaskParameter.py">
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
from .task_parameter import TaskParameter


class ImportDataTaskParameter(TaskParameter):
    """
    Represents import data task parameter.
    """

    swagger_types = {
        "data_source": "DataSource",
        "workbook": "FileSource",
        "import_option": "ImportOption",
        "target_data_source": "DataSource",
        "destination_workbook": "FileSource",
    }

    attribute_map = {
        "data_source": "DataSource",
        "workbook": "Workbook",
        "import_option": "ImportOption",
        "target_data_source": "TargetDataSource",
        "destination_workbook": "DestinationWorkbook",
    }

    @staticmethod
    def get_swagger_types():
        return ImportDataTaskParameter.swagger_types

    @staticmethod
    def get_attribute_map():
        return ImportDataTaskParameter.attribute_map

    def __init__(
        self,
        data_source=None,
        workbook=None,
        import_option=None,
        target_data_source=None,
        destination_workbook=None,
        **kw
    ):
        """
        ImportDataTaskParameter - a model defined in Swagger
        """
        self.container = {}
        self.container["data_source"] = None
        self.container["workbook"] = None
        self.container["import_option"] = None
        self.container["target_data_source"] = None
        self.container["destination_workbook"] = None
        params = locals()
        self.data_source = data_source
        if "data_source" in params:
            self.data_source = params["data_source"]

        self.workbook = workbook
        if "workbook" in params:
            self.workbook = params["workbook"]

        self.import_option = import_option
        if "import_option" in params:
            self.import_option = params["import_option"]

        self.target_data_source = target_data_source
        if "target_data_source" in params:
            self.target_data_source = params["target_data_source"]

        self.destination_workbook = destination_workbook
        if "destination_workbook" in params:
            self.destination_workbook = params["destination_workbook"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
