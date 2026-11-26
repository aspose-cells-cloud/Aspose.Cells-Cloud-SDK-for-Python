# coding: utf-8
"""
<copyright company="Aspose" file="DataTransformationRequest.py">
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


class DataTransformationRequest(object):
    """
    Data Transformation Request
    """

    swagger_types = {
        "file_info": "FileInfo",
        "data_source": "DataSource",
        "load_data": "LoadData",
        "applied_steps": "list[AppliedStep]",
        "region": "str",
        "out_format": "str",
    }

    attribute_map = {
        "file_info": "FileInfo",
        "data_source": "DataSource",
        "load_data": "LoadData",
        "applied_steps": "AppliedSteps",
        "region": "Region",
        "out_format": "OutFormat",
    }

    @staticmethod
    def get_swagger_types():
        return DataTransformationRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return DataTransformationRequest.attribute_map

    def __init__(
        self,
        file_info=None,
        data_source=None,
        load_data=None,
        applied_steps=None,
        region=None,
        out_format=None,
        **kw
    ):
        """
        DataTransformationRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["file_info"] = None
        self.container["data_source"] = None
        self.container["load_data"] = None
        self.container["applied_steps"] = None
        self.container["region"] = None
        self.container["out_format"] = None
        params = locals()
        self.file_info = file_info
        if "file_info" in params:
            self.file_info = params["file_info"]

        self.data_source = data_source
        if "data_source" in params:
            self.data_source = params["data_source"]

        self.load_data = load_data
        if "load_data" in params:
            self.load_data = params["load_data"]

        self.applied_steps = applied_steps
        if "applied_steps" in params:
            self.applied_steps = params["applied_steps"]

        self.region = region
        if "region" in params:
            self.region = params["region"]

        self.out_format = out_format
        if "out_format" in params:
            self.out_format = params["out_format"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
