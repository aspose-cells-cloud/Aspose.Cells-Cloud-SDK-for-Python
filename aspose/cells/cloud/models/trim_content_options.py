# coding: utf-8
"""
<copyright company="Aspose" file="TrimContentOptions.py">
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


class TrimContentOptions(object):
    """ """

    swagger_types = {
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "trim_content": "str",
        "trim_leading": "bool",
        "trim_trailing": "bool",
        "trim_space_between_word_to1": "bool",
        "trim_non_breaking_spaces": "bool",
        "remove_extra_line_breaks": "bool",
        "remove_all_line_breaks": "bool",
        "scope_options": "ScopeOptions",
    }

    attribute_map = {
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "trim_content": "TrimContent",
        "trim_leading": "TrimLeading",
        "trim_trailing": "TrimTrailing",
        "trim_space_between_word_to1": "TrimSpaceBetweenWordTo1",
        "trim_non_breaking_spaces": "TrimNonBreakingSpaces",
        "remove_extra_line_breaks": "RemoveExtraLineBreaks",
        "remove_all_line_breaks": "RemoveAllLineBreaks",
        "scope_options": "ScopeOptions",
    }

    @staticmethod
    def get_swagger_types():
        return TrimContentOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return TrimContentOptions.attribute_map

    def __init__(
        self,
        data_source=None,
        file_info=None,
        trim_content=None,
        trim_leading=None,
        trim_trailing=None,
        trim_space_between_word_to1=None,
        trim_non_breaking_spaces=None,
        remove_extra_line_breaks=None,
        remove_all_line_breaks=None,
        scope_options=None,
        **kw
    ):
        """
        TrimContentOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["data_source"] = None
        self.container["file_info"] = None
        self.container["trim_content"] = None
        self.container["trim_leading"] = None
        self.container["trim_trailing"] = None
        self.container["trim_space_between_word_to1"] = None
        self.container["trim_non_breaking_spaces"] = None
        self.container["remove_extra_line_breaks"] = None
        self.container["remove_all_line_breaks"] = None
        self.container["scope_options"] = None
        params = locals()
        self.data_source = data_source
        if "data_source" in params:
            self.data_source = params["data_source"]

        self.file_info = file_info
        if "file_info" in params:
            self.file_info = params["file_info"]

        self.trim_content = trim_content
        if "trim_content" in params:
            self.trim_content = params["trim_content"]

        self.trim_leading = trim_leading
        if "trim_leading" in params:
            self.trim_leading = params["trim_leading"]

        self.trim_trailing = trim_trailing
        if "trim_trailing" in params:
            self.trim_trailing = params["trim_trailing"]

        self.trim_space_between_word_to1 = trim_space_between_word_to1
        if "trim_space_between_word_to1" in params:
            self.trim_space_between_word_to1 = params["trim_space_between_word_to1"]

        self.trim_non_breaking_spaces = trim_non_breaking_spaces
        if "trim_non_breaking_spaces" in params:
            self.trim_non_breaking_spaces = params["trim_non_breaking_spaces"]

        self.remove_extra_line_breaks = remove_extra_line_breaks
        if "remove_extra_line_breaks" in params:
            self.remove_extra_line_breaks = params["remove_extra_line_breaks"]

        self.remove_all_line_breaks = remove_all_line_breaks
        if "remove_all_line_breaks" in params:
            self.remove_all_line_breaks = params["remove_all_line_breaks"]

        self.scope_options = scope_options
        if "scope_options" in params:
            self.scope_options = params["scope_options"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
