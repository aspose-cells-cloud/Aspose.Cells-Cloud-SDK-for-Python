# coding: utf-8
"""
<copyright company="Aspose" file="DisplayUnitLabelResponse.py">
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


class DisplayUnitLabelResponse(CellsCloudResponse):
    """
    Represents the DisplayUnitLabel Response.
    """

    swagger_types = {
        "display_unit_label": "DisplayUnitLabel",
        "code": "int",
        "status": "str",
    }

    attribute_map = {
        "display_unit_label": "DisplayUnitLabel",
        "code": "Code",
        "status": "Status",
    }

    @staticmethod
    def get_swagger_types():
        return DisplayUnitLabelResponse.swagger_types

    @staticmethod
    def get_attribute_map():
        return DisplayUnitLabelResponse.attribute_map

    def __init__(self, display_unit_label=None, code=None, status=None, **kw):
        """
        DisplayUnitLabelResponse - a model defined in Swagger
        """
        self.container = {}
        self.container["display_unit_label"] = None
        self.container["code"] = None
        self.container["status"] = None
        params = locals()
        self.display_unit_label = display_unit_label
        if "display_unit_label" in params:
            self.display_unit_label = params["display_unit_label"]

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
