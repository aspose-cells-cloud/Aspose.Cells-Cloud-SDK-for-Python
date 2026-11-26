# coding: utf-8
"""
<copyright company="Aspose" file="AddTextOptions.py">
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


class AddTextOptions(BaseOperateOptions):
    """
    Class summary: The features of this class include hands-on learning activities, group
    projects, interactive discussions, guest speakers, and field trips to real-world
    applications.
    """

    swagger_types = {
        "name": "str",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "scope_options": "ScopeOptions",
        "text": "str",
        "select_poistion": "str",
        "select_text": "str",
        "skip_empty_cells": "bool",
    }

    attribute_map = {
        "name": "Name",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "scope_options": "ScopeOptions",
        "text": "Text",
        "select_poistion": "SelectPoistion",
        "select_text": "SelectText",
        "skip_empty_cells": "SkipEmptyCells",
    }

    @staticmethod
    def get_swagger_types():
        return AddTextOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return AddTextOptions.attribute_map

    def __init__(
        self,
        name=None,
        data_source=None,
        file_info=None,
        scope_options=None,
        text=None,
        select_poistion=None,
        select_text=None,
        skip_empty_cells=None,
        **kw
    ):
        """
        AddTextOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["data_source"] = None
        self.container["file_info"] = None
        self.container["scope_options"] = None
        self.container["text"] = None
        self.container["select_poistion"] = None
        self.container["select_text"] = None
        self.container["skip_empty_cells"] = None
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

        self.scope_options = scope_options
        if "scope_options" in params:
            self.scope_options = params["scope_options"]

        self.text = text
        if "text" in params:
            self.text = params["text"]

        self.select_poistion = select_poistion
        if "select_poistion" in params:
            self.select_poistion = params["select_poistion"]

        self.select_text = select_text
        if "select_text" in params:
            self.select_text = params["select_text"]

        self.skip_empty_cells = skip_empty_cells
        if "skip_empty_cells" in params:
            self.skip_empty_cells = params["skip_empty_cells"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
