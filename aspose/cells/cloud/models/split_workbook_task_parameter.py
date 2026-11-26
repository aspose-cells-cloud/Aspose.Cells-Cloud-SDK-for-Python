# coding: utf-8
"""
<copyright company="Aspose" file="SplitWorkbookTaskParameter.py">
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


class SplitWorkbookTaskParameter(TaskParameter):
    """
    Represents split workbook task parameter.
    """

    swagger_types = {
        "workbook": "FileSource",
        "destination_file_position": "FileSource",
        "data_source": "DataSource",
        "target_data_source": "DataSource",
        "destination_file_format": "str",
        "split_name_rule": "str",
        "vertical_resolution": "int",
        "horizontal_resolution": "int",
    }

    attribute_map = {
        "workbook": "Workbook",
        "destination_file_position": "DestinationFilePosition",
        "data_source": "DataSource",
        "target_data_source": "TargetDataSource",
        "destination_file_format": "DestinationFileFormat",
        "split_name_rule": "SplitNameRule",
        "vertical_resolution": "VerticalResolution",
        "horizontal_resolution": "HorizontalResolution",
    }

    @staticmethod
    def get_swagger_types():
        return SplitWorkbookTaskParameter.swagger_types

    @staticmethod
    def get_attribute_map():
        return SplitWorkbookTaskParameter.attribute_map

    def __init__(
        self,
        workbook=None,
        destination_file_position=None,
        data_source=None,
        target_data_source=None,
        destination_file_format=None,
        split_name_rule=None,
        vertical_resolution=None,
        horizontal_resolution=None,
        **kw
    ):
        """
        SplitWorkbookTaskParameter - a model defined in Swagger
        """
        self.container = {}
        self.container["workbook"] = None
        self.container["destination_file_position"] = None
        self.container["data_source"] = None
        self.container["target_data_source"] = None
        self.container["destination_file_format"] = None
        self.container["split_name_rule"] = None
        self.container["vertical_resolution"] = None
        self.container["horizontal_resolution"] = None
        params = locals()
        self.workbook = workbook
        if "workbook" in params:
            self.workbook = params["workbook"]

        self.destination_file_position = destination_file_position
        if "destination_file_position" in params:
            self.destination_file_position = params["destination_file_position"]

        self.data_source = data_source
        if "data_source" in params:
            self.data_source = params["data_source"]

        self.target_data_source = target_data_source
        if "target_data_source" in params:
            self.target_data_source = params["target_data_source"]

        self.destination_file_format = destination_file_format
        if "destination_file_format" in params:
            self.destination_file_format = params["destination_file_format"]

        self.split_name_rule = split_name_rule
        if "split_name_rule" in params:
            self.split_name_rule = params["split_name_rule"]

        self.vertical_resolution = vertical_resolution
        if "vertical_resolution" in params:
            self.vertical_resolution = params["vertical_resolution"]

        self.horizontal_resolution = horizontal_resolution
        if "horizontal_resolution" in params:
            self.horizontal_resolution = params["horizontal_resolution"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
