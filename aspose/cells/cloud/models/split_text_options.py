# coding: utf-8
"""
<copyright company="Aspose" file="SplitTextOptions.py">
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


class SplitTextOptions(BaseOperateOptions):
    """
    Appliance features: 1. Automatic defrost system 2. Energy-efficient LED lighting 3.
    Adjustable glass shelves 4. Ice and water dispenser with filtration system
    """

    swagger_types = {
        "name": "str",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "worksheet": "str",
        "range": "str",
        "split_delimiters_type": "str",
        "custom_delimiter": "str",
        "keep_delimiters_in_resulting_cells": "bool",
        "keep_delimiters_position": "str",
        "how_to_split": "str",
    }

    attribute_map = {
        "name": "Name",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "worksheet": "Worksheet",
        "range": "Range",
        "split_delimiters_type": "SplitDelimitersType",
        "custom_delimiter": "CustomDelimiter",
        "keep_delimiters_in_resulting_cells": "KeepDelimitersInResultingCells",
        "keep_delimiters_position": "KeepDelimitersPosition",
        "how_to_split": "HowToSplit",
    }

    @staticmethod
    def get_swagger_types():
        return SplitTextOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return SplitTextOptions.attribute_map

    def __init__(
        self,
        name=None,
        data_source=None,
        file_info=None,
        worksheet=None,
        range=None,
        split_delimiters_type=None,
        custom_delimiter=None,
        keep_delimiters_in_resulting_cells=None,
        keep_delimiters_position=None,
        how_to_split=None,
        **kw
    ):
        """
        SplitTextOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["data_source"] = None
        self.container["file_info"] = None
        self.container["worksheet"] = None
        self.container["range"] = None
        self.container["split_delimiters_type"] = None
        self.container["custom_delimiter"] = None
        self.container["keep_delimiters_in_resulting_cells"] = None
        self.container["keep_delimiters_position"] = None
        self.container["how_to_split"] = None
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

        self.worksheet = worksheet
        if "worksheet" in params:
            self.worksheet = params["worksheet"]

        self.range = range
        if "range" in params:
            self.range = params["range"]

        self.split_delimiters_type = split_delimiters_type
        if "split_delimiters_type" in params:
            self.split_delimiters_type = params["split_delimiters_type"]

        self.custom_delimiter = custom_delimiter
        if "custom_delimiter" in params:
            self.custom_delimiter = params["custom_delimiter"]

        self.keep_delimiters_in_resulting_cells = keep_delimiters_in_resulting_cells
        if "keep_delimiters_in_resulting_cells" in params:
            self.keep_delimiters_in_resulting_cells = params[
                "keep_delimiters_in_resulting_cells"
            ]

        self.keep_delimiters_position = keep_delimiters_position
        if "keep_delimiters_position" in params:
            self.keep_delimiters_position = params["keep_delimiters_position"]

        self.how_to_split = how_to_split
        if "how_to_split" in params:
            self.how_to_split = params["how_to_split"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
