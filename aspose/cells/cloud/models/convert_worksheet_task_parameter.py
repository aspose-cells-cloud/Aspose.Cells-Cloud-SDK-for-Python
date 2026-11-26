# coding: utf-8
"""
<copyright company="Aspose" file="ConvertWorksheetTaskParameter.py">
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


class ConvertWorksheetTaskParameter(TaskParameter):
    """
    Represents convert worksheet task parameter.
    """

    swagger_types = {
        "data_source": "DataSource",
        "workbook": "FileSource",
        "sheet": "str",
        "target_data_source": "DataSource",
        "target": "FileSource",
        "format": "str",
        "area": "str",
        "page_index": "int",
        "vertical_resolution": "int",
        "horizontal_resolution": "int",
    }

    attribute_map = {
        "data_source": "DataSource",
        "workbook": "Workbook",
        "sheet": "Sheet",
        "target_data_source": "TargetDataSource",
        "target": "Target",
        "format": "Format",
        "area": "Area",
        "page_index": "PageIndex",
        "vertical_resolution": "VerticalResolution",
        "horizontal_resolution": "HorizontalResolution",
    }

    @staticmethod
    def get_swagger_types():
        return ConvertWorksheetTaskParameter.swagger_types

    @staticmethod
    def get_attribute_map():
        return ConvertWorksheetTaskParameter.attribute_map

    def __init__(
        self,
        data_source=None,
        workbook=None,
        sheet=None,
        target_data_source=None,
        target=None,
        format=None,
        area=None,
        page_index=None,
        vertical_resolution=None,
        horizontal_resolution=None,
        **kw
    ):
        """
        ConvertWorksheetTaskParameter - a model defined in Swagger
        """
        self.container = {}
        self.container["data_source"] = None
        self.container["workbook"] = None
        self.container["sheet"] = None
        self.container["target_data_source"] = None
        self.container["target"] = None
        self.container["format"] = None
        self.container["area"] = None
        self.container["page_index"] = None
        self.container["vertical_resolution"] = None
        self.container["horizontal_resolution"] = None
        params = locals()
        self.data_source = data_source
        if "data_source" in params:
            self.data_source = params["data_source"]

        self.workbook = workbook
        if "workbook" in params:
            self.workbook = params["workbook"]

        self.sheet = sheet
        if "sheet" in params:
            self.sheet = params["sheet"]

        self.target_data_source = target_data_source
        if "target_data_source" in params:
            self.target_data_source = params["target_data_source"]

        self.target = target
        if "target" in params:
            self.target = params["target"]

        self.format = format
        if "format" in params:
            self.format = params["format"]

        self.area = area
        if "area" in params:
            self.area = params["area"]

        self.page_index = page_index
        if "page_index" in params:
            self.page_index = params["page_index"]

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
