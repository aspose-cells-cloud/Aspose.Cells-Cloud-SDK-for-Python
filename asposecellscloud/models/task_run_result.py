# coding: utf-8
"""
<copyright company="Aspose" file="TaskRunResult.py">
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


class TaskRunResult(object):
    """
    Represents task run result.
    """

    swagger_types = {
        "description": "str",
        "out_file_list": "list[DataSource]",
    }

    attribute_map = {
        "description": "Description",
        "out_file_list": "OutFileList",
    }

    @staticmethod
    def get_swagger_types():
        return TaskRunResult.swagger_types

    @staticmethod
    def get_attribute_map():
        return TaskRunResult.attribute_map

    def __init__(self, description=None, out_file_list=None, **kw):
        """
        TaskRunResult - a model defined in Swagger
        """
        self.container = {}
        self.container["description"] = None
        self.container["out_file_list"] = None
        params = locals()
        self.description = description
        if "description" in params:
            self.description = params["description"]

        self.out_file_list = out_file_list
        if "out_file_list" in params:
            self.out_file_list = params["out_file_list"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
