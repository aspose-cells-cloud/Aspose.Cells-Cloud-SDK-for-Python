# coding: utf-8
"""
<copyright company="Aspose" file="ConvertWorksheetOptions.py">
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
from .base_operate_options import BaseOperateOptions


class ConvertWorksheetOptions(BaseOperateOptions):
    """ """

    swagger_types = {
        "name": "str",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "worksheet_name": "str",
        "page_setup": "PageSetup",
        "image_or_print_options": "ImageOrPrintOptions",
        "convert_format": "str",
        "check_excel_restriction": "bool",
        "region": "str",
    }

    attribute_map = {
        "name": "Name",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "worksheet_name": "WorksheetName",
        "page_setup": "PageSetup",
        "image_or_print_options": "ImageOrPrintOptions",
        "convert_format": "ConvertFormat",
        "check_excel_restriction": "CheckExcelRestriction",
        "region": "Region",
    }

    @staticmethod
    def get_swagger_types():
        return ConvertWorksheetOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return ConvertWorksheetOptions.attribute_map

    def __init__(
        self,
        name=None,
        data_source=None,
        file_info=None,
        worksheet_name=None,
        page_setup=None,
        image_or_print_options=None,
        convert_format=None,
        check_excel_restriction=None,
        region=None,
        **kw
    ):
        """
        ConvertWorksheetOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["data_source"] = None
        self.container["file_info"] = None
        self.container["worksheet_name"] = None
        self.container["page_setup"] = None
        self.container["image_or_print_options"] = None
        self.container["convert_format"] = None
        self.container["check_excel_restriction"] = None
        self.container["region"] = None
        params = locals()
        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.data_source = data_source
        if "data_source" in params:
            self.data_source = params["data_source"]

        self.file_info = file_info
        if "file_info" in params:
            self.file_info = params["file_info"]

        self.worksheet_name = worksheet_name
        if "worksheet_name" in params:
            self.worksheet_name = params["worksheet_name"]

        self.page_setup = page_setup
        if "page_setup" in params:
            self.page_setup = params["page_setup"]

        self.image_or_print_options = image_or_print_options
        if "image_or_print_options" in params:
            self.image_or_print_options = params["image_or_print_options"]

        self.convert_format = convert_format
        if "convert_format" in params:
            self.convert_format = params["convert_format"]

        self.check_excel_restriction = check_excel_restriction
        if "check_excel_restriction" in params:
            self.check_excel_restriction = params["check_excel_restriction"]

        self.region = region
        if "region" in params:
            self.region = params["region"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
