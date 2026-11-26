# coding: utf-8
"""
<copyright company="Aspose" file="ConvertTaskParameter.py">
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


class ConvertTaskParameter(TaskParameter):
    """
    Represents convert task parameter.
    """

    swagger_types = {
        "data_source": "DataSource",
        "workbook": "FileSource",
        "destination_file": "str",
        "region": "str",
        "save_options": "SaveOptions",
    }

    attribute_map = {
        "data_source": "DataSource",
        "workbook": "Workbook",
        "destination_file": "DestinationFile",
        "region": "Region",
        "save_options": "SaveOptions",
    }

    @staticmethod
    def get_swagger_types():
        return ConvertTaskParameter.swagger_types

    @staticmethod
    def get_attribute_map():
        return ConvertTaskParameter.attribute_map

    def __init__(
        self,
        data_source=None,
        workbook=None,
        destination_file=None,
        region=None,
        save_options=None,
        **kw
    ):
        """
        ConvertTaskParameter - a model defined in Swagger
        """
        self.container = {}
        self.container["data_source"] = None
        self.container["workbook"] = None
        self.container["destination_file"] = None
        self.container["region"] = None
        self.container["save_options"] = None
        params = locals()
        self.data_source = data_source
        if "data_source" in params:
            self.data_source = params["data_source"]

        self.workbook = workbook
        if "workbook" in params:
            self.workbook = params["workbook"]

        self.destination_file = destination_file
        if "destination_file" in params:
            self.destination_file = params["destination_file"]

        self.region = region
        if "region" in params:
            self.region = params["region"]

        self.save_options = save_options
        if "save_options" in params:
            self.save_options = params["save_options"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
