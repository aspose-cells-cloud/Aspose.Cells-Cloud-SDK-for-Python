# coding: utf-8
"""
<copyright company="Aspose" file="FileSource.py">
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


class FileSource(object):
    """
    I'm sorry, I just realized you didn't provide any features for me to summarize. Please
    provide the features you'd like me to summarize for the class.
    """

    swagger_types = {
        "file_source_type": "str",
        "file_path": "str",
    }

    attribute_map = {
        "file_source_type": "FileSourceType",
        "file_path": "FilePath",
    }

    @staticmethod
    def get_swagger_types():
        return FileSource.swagger_types

    @staticmethod
    def get_attribute_map():
        return FileSource.attribute_map

    def __init__(self, file_source_type=None, file_path=None, **kw):
        """
        FileSource - a model defined in Swagger
        """
        self.container = {}
        self.container["file_source_type"] = None
        self.container["file_path"] = None
        params = locals()
        self.file_source_type = file_source_type
        if "file_source_type" in params:
            self.file_source_type = params["file_source_type"]

        self.file_path = file_path
        if "file_path" in params:
            self.file_path = params["file_path"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
