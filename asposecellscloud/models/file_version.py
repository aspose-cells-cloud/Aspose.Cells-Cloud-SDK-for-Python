# coding: utf-8
"""
<copyright company="Aspose" file="FileVersion.py">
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
from .storage_file import StorageFile


class FileVersion(StorageFile):
    """
    File Version
    """

    swagger_types = {
        "version_id": "str",
        "is_latest": "bool",
        "name": "str",
        "is_folder": "bool",
        "modified_date": "str",
        "size": "int",
        "path": "str",
    }

    attribute_map = {
        "version_id": "VersionId",
        "is_latest": "IsLatest",
        "name": "Name",
        "is_folder": "IsFolder",
        "modified_date": "ModifiedDate",
        "size": "Size",
        "path": "Path",
    }

    @staticmethod
    def get_swagger_types():
        return FileVersion.swagger_types

    @staticmethod
    def get_attribute_map():
        return FileVersion.attribute_map

    def __init__(
        self,
        version_id=None,
        is_latest=None,
        name=None,
        is_folder=None,
        modified_date=None,
        size=None,
        path=None,
        **kw
    ):
        """
        FileVersion - a model defined in Swagger
        """
        self.container = {}
        self.container["version_id"] = None
        self.container["is_latest"] = None
        self.container["name"] = None
        self.container["is_folder"] = None
        self.container["modified_date"] = None
        self.container["size"] = None
        self.container["path"] = None
        params = locals()
        self.version_id = version_id
        if "version_id" in params:
            self.version_id = params["version_id"]

        self.is_latest = is_latest
        if "is_latest" in params:
            self.is_latest = params["is_latest"]

        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.is_folder = is_folder
        if "is_folder" in params:
            self.is_folder = params["is_folder"]

        self.modified_date = modified_date
        if "modified_date" in params:
            self.modified_date = params["modified_date"]

        self.size = size
        if "size" in params:
            self.size = params["size"]

        self.path = path
        if "path" in params:
            self.path = params["path"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
