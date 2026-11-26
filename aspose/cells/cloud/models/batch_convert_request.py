# coding: utf-8
"""
<copyright company="Aspose" file="BatchConvertRequest.py">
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


class BatchConvertRequest(object):
    """
    Indicates batch convert file request
    """

    swagger_types = {
        "source_folder": "str",
        "source_storage": "str",
        "match_condition": "MatchConditionRequest",
        "format": "str",
        "out_folder": "str",
        "out_storage": "str",
        "region": "str",
        "page_wide_fit_on_per_sheet": "bool",
        "page_tall_fit_on_per_sheet": "bool",
        "save_options": "SaveOptions",
    }

    attribute_map = {
        "source_folder": "SourceFolder",
        "source_storage": "SourceStorage",
        "match_condition": "MatchCondition",
        "format": "Format",
        "out_folder": "OutFolder",
        "out_storage": "OutStorage",
        "region": "Region",
        "page_wide_fit_on_per_sheet": "PageWideFitOnPerSheet",
        "page_tall_fit_on_per_sheet": "PageTallFitOnPerSheet",
        "save_options": "SaveOptions",
    }

    @staticmethod
    def get_swagger_types():
        return BatchConvertRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return BatchConvertRequest.attribute_map

    def __init__(
        self,
        source_folder=None,
        source_storage=None,
        match_condition=None,
        format=None,
        out_folder=None,
        out_storage=None,
        region=None,
        page_wide_fit_on_per_sheet=None,
        page_tall_fit_on_per_sheet=None,
        save_options=None,
        **kw
    ):
        """
        BatchConvertRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["source_folder"] = None
        self.container["source_storage"] = None
        self.container["match_condition"] = None
        self.container["format"] = None
        self.container["out_folder"] = None
        self.container["out_storage"] = None
        self.container["region"] = None
        self.container["page_wide_fit_on_per_sheet"] = None
        self.container["page_tall_fit_on_per_sheet"] = None
        self.container["save_options"] = None
        params = locals()
        self.source_folder = source_folder
        if "source_folder" in params:
            self.source_folder = params["source_folder"]

        self.source_storage = source_storage
        if "source_storage" in params:
            self.source_storage = params["source_storage"]

        self.match_condition = match_condition
        if "match_condition" in params:
            self.match_condition = params["match_condition"]

        self.format = format
        if "format" in params:
            self.format = params["format"]

        self.out_folder = out_folder
        if "out_folder" in params:
            self.out_folder = params["out_folder"]

        self.out_storage = out_storage
        if "out_storage" in params:
            self.out_storage = params["out_storage"]

        self.region = region
        if "region" in params:
            self.region = params["region"]

        self.page_wide_fit_on_per_sheet = page_wide_fit_on_per_sheet
        if "page_wide_fit_on_per_sheet" in params:
            self.page_wide_fit_on_per_sheet = params["page_wide_fit_on_per_sheet"]

        self.page_tall_fit_on_per_sheet = page_tall_fit_on_per_sheet
        if "page_tall_fit_on_per_sheet" in params:
            self.page_tall_fit_on_per_sheet = params["page_tall_fit_on_per_sheet"]

        self.save_options = save_options
        if "save_options" in params:
            self.save_options = params["save_options"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
