# coding: utf-8
"""
<copyright company="Aspose" file="AnalyzedResult.py">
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


class AnalyzedResult(object):
    """
    Represents results of analyzed data.
    """

    swagger_types = {
        "filename": "str",
        "description": "str",
        "basic_statistics": "ExcelDataStatistics",
        "results": "list[AnalyzedTableDescription]",
        "suggested_file": "str",
    }

    attribute_map = {
        "filename": "Filename",
        "description": "Description",
        "basic_statistics": "BasicStatistics",
        "results": "Results",
        "suggested_file": "SuggestedFile",
    }

    @staticmethod
    def get_swagger_types():
        return AnalyzedResult.swagger_types

    @staticmethod
    def get_attribute_map():
        return AnalyzedResult.attribute_map

    def __init__(
        self,
        filename=None,
        description=None,
        basic_statistics=None,
        results=None,
        suggested_file=None,
        **kw
    ):
        """
        AnalyzedResult - a model defined in Swagger
        """
        self.container = {}
        self.container["filename"] = None
        self.container["description"] = None
        self.container["basic_statistics"] = None
        self.container["results"] = None
        self.container["suggested_file"] = None
        params = locals()
        self.filename = filename
        if "filename" in params:
            self.filename = params["filename"]

        self.description = description
        if "description" in params:
            self.description = params["description"]

        self.basic_statistics = basic_statistics
        if "basic_statistics" in params:
            self.basic_statistics = params["basic_statistics"]

        self.results = results
        if "results" in params:
            self.results = params["results"]

        self.suggested_file = suggested_file
        if "suggested_file" in params:
            self.suggested_file = params["suggested_file"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
