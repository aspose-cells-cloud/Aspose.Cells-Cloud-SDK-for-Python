# coding: utf-8
"""
<copyright company="Aspose" file="ConvertTextOptions.py">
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


class ConvertTextOptions(BaseOperateOptions):
    """
    Class summary: The features of the new smartphone include a high-resolution display,
    multiple camera lenses for versatile photography, a fast processor for seamless performance,
    and a larger battery for extended usage time.
    """

    swagger_types = {
        "name": "str",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "scope_options": "ScopeOptions",
        "convert_text_type": "str",
        "source_characters": "str",
        "target_characters": "str",
    }

    attribute_map = {
        "name": "Name",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "scope_options": "ScopeOptions",
        "convert_text_type": "ConvertTextType",
        "source_characters": "SourceCharacters",
        "target_characters": "TargetCharacters",
    }

    @staticmethod
    def get_swagger_types():
        return ConvertTextOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return ConvertTextOptions.attribute_map

    def __init__(
        self,
        name=None,
        data_source=None,
        file_info=None,
        scope_options=None,
        convert_text_type=None,
        source_characters=None,
        target_characters=None,
        **kw
    ):
        """
        ConvertTextOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["data_source"] = None
        self.container["file_info"] = None
        self.container["scope_options"] = None
        self.container["convert_text_type"] = None
        self.container["source_characters"] = None
        self.container["target_characters"] = None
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

        self.convert_text_type = convert_text_type
        if "convert_text_type" in params:
            self.convert_text_type = params["convert_text_type"]

        self.source_characters = source_characters
        if "source_characters" in params:
            self.source_characters = params["source_characters"]

        self.target_characters = target_characters
        if "target_characters" in params:
            self.target_characters = params["target_characters"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
