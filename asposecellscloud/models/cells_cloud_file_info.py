# coding: utf-8
"""
<copyright company="Aspose" file="CellsCloudFileInfo.py">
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


class CellsCloudFileInfo(object):
    """
    Cells Cloud File information description.
    """

    swagger_types = {
        "name": "str",
        "size": "int",
        "folder": "str",
        "storage": "str",
    }

    attribute_map = {
        "name": "Name",
        "size": "Size",
        "folder": "Folder",
        "storage": "Storage",
    }

    @staticmethod
    def get_swagger_types():
        return CellsCloudFileInfo.swagger_types

    @staticmethod
    def get_attribute_map():
        return CellsCloudFileInfo.attribute_map

    def __init__(self, name=None, size=None, folder=None, storage=None, **kw):
        """
        CellsCloudFileInfo - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["size"] = None
        self.container["folder"] = None
        self.container["storage"] = None
        params = locals()
        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.size = size
        if "size" in params:
            self.size = params["size"]

        self.folder = folder
        if "folder" in params:
            self.folder = params["folder"]

        self.storage = storage
        if "storage" in params:
            self.storage = params["storage"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
