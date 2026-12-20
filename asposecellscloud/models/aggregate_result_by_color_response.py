# coding: utf-8
"""
<copyright company="Aspose" file="AggregateResultByColorResponse.py">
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
from .cells_cloud_response import CellsCloudResponse


class AggregateResultByColorResponse(CellsCloudResponse):
    """
    Represents the response containing aggregate results grouped and summarized by cell color.
    """

    swagger_types = {
        "aggregate_results": "list[AggregateResultByColor]",
        "code": "int",
        "status": "str",
    }

    attribute_map = {
        "aggregate_results": "AggregateResults",
        "code": "Code",
        "status": "Status",
    }

    @staticmethod
    def get_swagger_types():
        return AggregateResultByColorResponse.swagger_types

    @staticmethod
    def get_attribute_map():
        return AggregateResultByColorResponse.attribute_map

    def __init__(self, aggregate_results=None, code=None, status=None, **kw):
        """
        AggregateResultByColorResponse - a model defined in Swagger
        """
        self.container = {}
        self.container["aggregate_results"] = None
        self.container["code"] = None
        self.container["status"] = None
        params = locals()
        self.aggregate_results = aggregate_results
        if "aggregate_results" in params:
            self.aggregate_results = params["aggregate_results"]

        self.code = code
        if "code" in params:
            self.code = params["code"]

        self.status = status
        if "status" in params:
            self.status = params["status"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
