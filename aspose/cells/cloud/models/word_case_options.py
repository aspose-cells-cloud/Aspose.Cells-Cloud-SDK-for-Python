# coding: utf-8
"""
<copyright company="Aspose" file="WordCaseOptions.py">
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


class WordCaseOptions(object):
    """
    I'm here to assist you. Please provide the features you would like me to summarize for the
    class.
    """

    swagger_types = {
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "word_case_type": "str",
        "scope_options": "ScopeOptions",
    }

    attribute_map = {
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "word_case_type": "WordCaseType",
        "scope_options": "ScopeOptions",
    }

    @staticmethod
    def get_swagger_types():
        return WordCaseOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return WordCaseOptions.attribute_map

    def __init__(
        self,
        data_source=None,
        file_info=None,
        word_case_type=None,
        scope_options=None,
        **kw
    ):
        """
        WordCaseOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["data_source"] = None
        self.container["file_info"] = None
        self.container["word_case_type"] = None
        self.container["scope_options"] = None
        params = locals()
        self.data_source = data_source
        if "data_source" in params:
            self.data_source = params["data_source"]

        self.file_info = file_info
        if "file_info" in params:
            self.file_info = params["file_info"]

        self.word_case_type = word_case_type
        if "word_case_type" in params:
            self.word_case_type = params["word_case_type"]

        self.scope_options = scope_options
        if "scope_options" in params:
            self.scope_options = params["scope_options"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
