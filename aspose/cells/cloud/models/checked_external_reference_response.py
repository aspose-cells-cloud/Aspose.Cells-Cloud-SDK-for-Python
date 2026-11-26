# coding: utf-8
"""
<copyright company="Aspose" file="CheckedExternalReferenceResponse.py">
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


class CheckedExternalReferenceResponse(CellsCloudResponse):
    """ """

    swagger_types = {
        "reference_other_workbook": "bool",
        "reference_other_worksheet": "bool",
        "formulas": "list[str]",
        "code": "int",
        "status": "str",
    }

    attribute_map = {
        "reference_other_workbook": "ReferenceOtherWorkbook",
        "reference_other_worksheet": "ReferenceOtherWorksheet",
        "formulas": "Formulas",
        "code": "Code",
        "status": "Status",
    }

    @staticmethod
    def get_swagger_types():
        return CheckedExternalReferenceResponse.swagger_types

    @staticmethod
    def get_attribute_map():
        return CheckedExternalReferenceResponse.attribute_map

    def __init__(
        self,
        reference_other_workbook=None,
        reference_other_worksheet=None,
        formulas=None,
        code=None,
        status=None,
        **kw
    ):
        """
        CheckedExternalReferenceResponse - a model defined in Swagger
        """
        self.container = {}
        self.container["reference_other_workbook"] = None
        self.container["reference_other_worksheet"] = None
        self.container["formulas"] = None
        self.container["code"] = None
        self.container["status"] = None
        params = locals()
        self.reference_other_workbook = reference_other_workbook
        if "reference_other_workbook" in params:
            self.reference_other_workbook = params["reference_other_workbook"]

        self.reference_other_worksheet = reference_other_worksheet
        if "reference_other_worksheet" in params:
            self.reference_other_worksheet = params["reference_other_worksheet"]

        self.formulas = formulas
        if "formulas" in params:
            self.formulas = params["formulas"]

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
