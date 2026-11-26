# coding: utf-8
"""
<copyright company="Aspose" file="ImportJsonRequest.py">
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


class ImportJsonRequest(object):
    """
    Indicates import xml data request
    """

    swagger_types = {
        "json_file_source": "DataSource",
        "import_position": "ImportPosition",
        "json_content": "str",
    }

    attribute_map = {
        "json_file_source": "JsonFileSource",
        "import_position": "ImportPosition",
        "json_content": "JsonContent",
    }

    @staticmethod
    def get_swagger_types():
        return ImportJsonRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return ImportJsonRequest.attribute_map

    def __init__(
        self, json_file_source=None, import_position=None, json_content=None, **kw
    ):
        """
        ImportJsonRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["json_file_source"] = None
        self.container["import_position"] = None
        self.container["json_content"] = None
        params = locals()
        self.json_file_source = json_file_source
        if "json_file_source" in params:
            self.json_file_source = params["json_file_source"]

        self.import_position = import_position
        if "import_position" in params:
            self.import_position = params["import_position"]

        self.json_content = json_content
        if "json_content" in params:
            self.json_content = params["json_content"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
