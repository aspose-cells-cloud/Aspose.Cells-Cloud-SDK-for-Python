# coding: utf-8
"""
<copyright company="Aspose" file="WorksheetOperateParameter.py">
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
from .operate_parameter import OperateParameter


class WorksheetOperateParameter(OperateParameter):
    """
    Represents worksheet operate parameter.
    """

    swagger_types = {
        "name": "str",
        "sheet_type": "str",
        "new_name": "str",
        "moving_request": "WorksheetMovingRequest",
        "operate_type": "str",
    }

    attribute_map = {
        "name": "Name",
        "sheet_type": "SheetType",
        "new_name": "NewName",
        "moving_request": "MovingRequest",
        "operate_type": "OperateType",
    }

    @staticmethod
    def get_swagger_types():
        return WorksheetOperateParameter.swagger_types

    @staticmethod
    def get_attribute_map():
        return WorksheetOperateParameter.attribute_map

    def __init__(
        self,
        name=None,
        sheet_type=None,
        new_name=None,
        moving_request=None,
        operate_type=None,
        **kw
    ):
        """
        WorksheetOperateParameter - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["sheet_type"] = None
        self.container["new_name"] = None
        self.container["moving_request"] = None
        self.container["operate_type"] = None
        params = locals()
        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.sheet_type = sheet_type
        if "sheet_type" in params:
            self.sheet_type = params["sheet_type"]

        self.new_name = new_name
        if "new_name" in params:
            self.new_name = params["new_name"]

        self.moving_request = moving_request
        if "moving_request" in params:
            self.moving_request = params["moving_request"]

        self.operate_type = operate_type
        if "operate_type" in params:
            self.operate_type = params["operate_type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
