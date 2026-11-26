# coding: utf-8
"""
<copyright company="Aspose" file="FileInfo.py">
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


class FileInfo(object):
    """
    Represents file information.
    """

    swagger_types = {
        "filename": "str",
        "file_size": "int",
        "file_content": "str",
    }

    attribute_map = {
        "filename": "Filename",
        "file_size": "FileSize",
        "file_content": "FileContent",
    }

    @staticmethod
    def get_swagger_types():
        return FileInfo.swagger_types

    @staticmethod
    def get_attribute_map():
        return FileInfo.attribute_map

    def __init__(self, filename=None, file_size=None, file_content=None, **kw):
        """
        FileInfo - a model defined in Swagger
        """
        self.container = {}
        self.container["filename"] = None
        self.container["file_size"] = None
        self.container["file_content"] = None
        params = locals()
        self.filename = filename
        if "filename" in params:
            self.filename = params["filename"]

        self.file_size = file_size
        if "file_size" in params:
            self.file_size = params["file_size"]

        self.file_content = file_content
        if "file_content" in params:
            self.file_content = params["file_content"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
