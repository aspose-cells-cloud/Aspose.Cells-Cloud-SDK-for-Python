# coding: utf-8
"""
<copyright company="Aspose" file="ConvertWorkbookOptions.py">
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


class ConvertWorkbookOptions(BaseOperateOptions):
    """ """

    swagger_types = {
        "name": "str",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "page_setup": "PageSetup",
        "save_options": "SaveOptions",
        "convert_format": "str",
        "check_excel_restriction": "bool",
    }

    attribute_map = {
        "name": "Name",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "page_setup": "PageSetup",
        "save_options": "SaveOptions",
        "convert_format": "ConvertFormat",
        "check_excel_restriction": "CheckExcelRestriction",
    }

    @staticmethod
    def get_swagger_types():
        return ConvertWorkbookOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return ConvertWorkbookOptions.attribute_map

    def __init__(
        self,
        name=None,
        data_source=None,
        file_info=None,
        page_setup=None,
        save_options=None,
        convert_format=None,
        check_excel_restriction=None,
        **kw
    ):
        """
        ConvertWorkbookOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["data_source"] = None
        self.container["file_info"] = None
        self.container["page_setup"] = None
        self.container["save_options"] = None
        self.container["convert_format"] = None
        self.container["check_excel_restriction"] = None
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

        self.page_setup = page_setup
        if "page_setup" in params:
            self.page_setup = params["page_setup"]

        self.save_options = save_options
        if "save_options" in params:
            self.save_options = params["save_options"]

        self.convert_format = convert_format
        if "convert_format" in params:
            self.convert_format = params["convert_format"]

        self.check_excel_restriction = check_excel_restriction
        if "check_excel_restriction" in params:
            self.check_excel_restriction = params["check_excel_restriction"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
