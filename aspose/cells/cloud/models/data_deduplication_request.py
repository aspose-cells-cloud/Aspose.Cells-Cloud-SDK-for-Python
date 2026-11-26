# coding: utf-8
"""
<copyright company="Aspose" file="DataDeduplicationRequest.py">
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


class DataDeduplicationRequest(object):
    """ """

    swagger_types = {
        "file": "FileInfo",
        "deduplication_region": "DeduplicationRegion",
        "out_file_format": "str",
        "check_excel_restriction": "bool",
        "region": "str",
    }

    attribute_map = {
        "file": "File",
        "deduplication_region": "DeduplicationRegion",
        "out_file_format": "OutFileFormat",
        "check_excel_restriction": "CheckExcelRestriction",
        "region": "Region",
    }

    @staticmethod
    def get_swagger_types():
        return DataDeduplicationRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return DataDeduplicationRequest.attribute_map

    def __init__(
        self,
        file=None,
        deduplication_region=None,
        out_file_format=None,
        check_excel_restriction=None,
        region=None,
        **kw
    ):
        """
        DataDeduplicationRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["file"] = None
        self.container["deduplication_region"] = None
        self.container["out_file_format"] = None
        self.container["check_excel_restriction"] = None
        self.container["region"] = None
        params = locals()
        self.file = file
        if "file" in params:
            self.file = params["file"]

        self.deduplication_region = deduplication_region
        if "deduplication_region" in params:
            self.deduplication_region = params["deduplication_region"]

        self.out_file_format = out_file_format
        if "out_file_format" in params:
            self.out_file_format = params["out_file_format"]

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
