# coding: utf-8
"""
<copyright company="Aspose" file="ExcelDataStatistics.py">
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


class ExcelDataStatistics(object):
    """
    Represents Excel data statistics.
    """

    swagger_types = {
        "worksheet_data_statistics": "list[WorksheetDataStatistics]",
    }

    attribute_map = {
        "worksheet_data_statistics": "WorksheetDataStatistics",
    }

    @staticmethod
    def get_swagger_types():
        return ExcelDataStatistics.swagger_types

    @staticmethod
    def get_attribute_map():
        return ExcelDataStatistics.attribute_map

    def __init__(self, worksheet_data_statistics=None, **kw):
        """
        ExcelDataStatistics - a model defined in Swagger
        """
        self.container = {}
        self.container["worksheet_data_statistics"] = None
        params = locals()
        self.worksheet_data_statistics = worksheet_data_statistics
        if "worksheet_data_statistics" in params:
            self.worksheet_data_statistics = params["worksheet_data_statistics"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
