# coding: utf-8
"""
<copyright company="Aspose" file="ListObjectOperateParameter.py">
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


class ListObjectOperateParameter(OperateParameter):
    """
    Represents list object operate parameter.
    """

    swagger_types = {
        "list_object": "ListObject",
        "operate_type": "str",
    }

    attribute_map = {
        "list_object": "ListObject",
        "operate_type": "OperateType",
    }

    @staticmethod
    def get_swagger_types():
        return ListObjectOperateParameter.swagger_types

    @staticmethod
    def get_attribute_map():
        return ListObjectOperateParameter.attribute_map

    def __init__(self, list_object=None, operate_type=None, **kw):
        """
        ListObjectOperateParameter - a model defined in Swagger
        """
        self.container = {}
        self.container["list_object"] = None
        self.container["operate_type"] = None
        params = locals()
        self.list_object = list_object
        if "list_object" in params:
            self.list_object = params["list_object"]

        self.operate_type = operate_type
        if "operate_type" in params:
            self.operate_type = params["operate_type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
