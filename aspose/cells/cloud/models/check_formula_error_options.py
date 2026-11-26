# coding: utf-8
"""
<copyright company="Aspose" file="CheckFormulaErrorOptions.py">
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


class CheckFormulaErrorOptions(object):
    """ """

    swagger_types = {
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "sheet_name": "str",
        "chart_index": "int",
        "names": "list[str]",
    }

    attribute_map = {
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "sheet_name": "SheetName",
        "chart_index": "ChartIndex",
        "names": "Names",
    }

    @staticmethod
    def get_swagger_types():
        return CheckFormulaErrorOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return CheckFormulaErrorOptions.attribute_map

    def __init__(
        self,
        data_source=None,
        file_info=None,
        sheet_name=None,
        chart_index=None,
        names=None,
        **kw
    ):
        """
        CheckFormulaErrorOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["data_source"] = None
        self.container["file_info"] = None
        self.container["sheet_name"] = None
        self.container["chart_index"] = None
        self.container["names"] = None
        params = locals()
        self.data_source = data_source
        if "data_source" in params:
            self.data_source = params["data_source"]

        self.file_info = file_info
        if "file_info" in params:
            self.file_info = params["file_info"]

        self.sheet_name = sheet_name
        if "sheet_name" in params:
            self.sheet_name = params["sheet_name"]

        self.chart_index = chart_index
        if "chart_index" in params:
            self.chart_index = params["chart_index"]

        self.names = names
        if "names" in params:
            self.names = params["names"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
