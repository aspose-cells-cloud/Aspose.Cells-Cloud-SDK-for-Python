# coding: utf-8
"""
<copyright company="Aspose" file="CellsObjectOperateTaskParameter.py">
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


class CellsObjectOperateTaskParameter(TaskParameter):
    """
    Represents cells object operate task parameter.
    """

    swagger_types = {
        "operate_object": "OperateObject",
        "operate_parameter": "OperateParameter",
        "destination_data_source": "DataSource",
        "destination_workbook": "FileSource",
    }

    attribute_map = {
        "operate_object": "OperateObject",
        "operate_parameter": "OperateParameter",
        "destination_data_source": "DestinationDataSource",
        "destination_workbook": "DestinationWorkbook",
    }

    @staticmethod
    def get_swagger_types():
        return CellsObjectOperateTaskParameter.swagger_types

    @staticmethod
    def get_attribute_map():
        return CellsObjectOperateTaskParameter.attribute_map

    def __init__(
        self,
        operate_object=None,
        operate_parameter=None,
        destination_data_source=None,
        destination_workbook=None,
        **kw
    ):
        """
        CellsObjectOperateTaskParameter - a model defined in Swagger
        """
        self.container = {}
        self.container["operate_object"] = None
        self.container["operate_parameter"] = None
        self.container["destination_data_source"] = None
        self.container["destination_workbook"] = None
        params = locals()
        self.operate_object = operate_object
        if "operate_object" in params:
            self.operate_object = params["operate_object"]

        self.operate_parameter = operate_parameter
        if "operate_parameter" in params:
            self.operate_parameter = params["operate_parameter"]

        self.destination_data_source = destination_data_source
        if "destination_data_source" in params:
            self.destination_data_source = params["destination_data_source"]

        self.destination_workbook = destination_workbook
        if "destination_workbook" in params:
            self.destination_workbook = params["destination_workbook"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
