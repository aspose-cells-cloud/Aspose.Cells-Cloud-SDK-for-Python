# coding: utf-8
"""
<copyright company="Aspose" file="AnalyzeExcelRequest.py">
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


class AnalyzeExcelRequest(object):
    """
    Can you please provide the features that you would like me to summarize for the class?
    """

    swagger_types = {
        "files": "list[FileInfo]",
        "need_thumbnail": "bool",
        "build_suggestoin_sheet": "bool",
    }

    attribute_map = {
        "files": "Files",
        "need_thumbnail": "NeedThumbnail",
        "build_suggestoin_sheet": "BuildSuggestoinSheet",
    }

    @staticmethod
    def get_swagger_types():
        return AnalyzeExcelRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return AnalyzeExcelRequest.attribute_map

    def __init__(
        self, files=None, need_thumbnail=None, build_suggestoin_sheet=None, **kw
    ):
        """
        AnalyzeExcelRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["files"] = None
        self.container["need_thumbnail"] = None
        self.container["build_suggestoin_sheet"] = None
        params = locals()
        self.files = files
        if "files" in params:
            self.files = params["files"]

        self.need_thumbnail = need_thumbnail
        if "need_thumbnail" in params:
            self.need_thumbnail = params["need_thumbnail"]

        self.build_suggestoin_sheet = build_suggestoin_sheet
        if "build_suggestoin_sheet" in params:
            self.build_suggestoin_sheet = params["build_suggestoin_sheet"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
