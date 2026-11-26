# coding: utf-8
"""
<copyright company="Aspose" file="SmartMarkerTaskParameter.py">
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


class SmartMarkerTaskParameter(TaskParameter):
    """
    Represents smart marker task parameter.
    """

    swagger_types = {
        "source_workbook": "FileSource",
        "destination_workbook": "FileSource",
        "xml_file": "FileSource",
        "data_source": "DataSource",
        "target_data_source": "DataSource",
        "xml_file_data_source": "DataSource",
    }

    attribute_map = {
        "source_workbook": "SourceWorkbook",
        "destination_workbook": "DestinationWorkbook",
        "xml_file": "xmlFile",
        "data_source": "DataSource",
        "target_data_source": "TargetDataSource",
        "xml_file_data_source": "XMLFileDataSource",
    }

    @staticmethod
    def get_swagger_types():
        return SmartMarkerTaskParameter.swagger_types

    @staticmethod
    def get_attribute_map():
        return SmartMarkerTaskParameter.attribute_map

    def __init__(
        self,
        source_workbook=None,
        destination_workbook=None,
        xml_file=None,
        data_source=None,
        target_data_source=None,
        xml_file_data_source=None,
        **kw
    ):
        """
        SmartMarkerTaskParameter - a model defined in Swagger
        """
        self.container = {}
        self.container["source_workbook"] = None
        self.container["destination_workbook"] = None
        self.container["xml_file"] = None
        self.container["data_source"] = None
        self.container["target_data_source"] = None
        self.container["xml_file_data_source"] = None
        params = locals()
        self.source_workbook = source_workbook
        if "source_workbook" in params:
            self.source_workbook = params["source_workbook"]

        self.destination_workbook = destination_workbook
        if "destination_workbook" in params:
            self.destination_workbook = params["destination_workbook"]

        self.xml_file = xml_file
        if "xml_file" in params:
            self.xml_file = params["xml_file"]

        self.data_source = data_source
        if "data_source" in params:
            self.data_source = params["data_source"]

        self.target_data_source = target_data_source
        if "target_data_source" in params:
            self.target_data_source = params["target_data_source"]

        self.xml_file_data_source = xml_file_data_source
        if "xml_file_data_source" in params:
            self.xml_file_data_source = params["xml_file_data_source"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
