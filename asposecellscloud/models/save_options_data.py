# coding: utf-8
"""
<copyright company="Aspose" file="SaveOptionsData.py">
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


class SaveOptionsData(object):
    """
    Represents the data for a save operation, including the save options, target filename, and
    storage.
    """

    swagger_types = {
        "save_options": "SaveOptions",
        "filename": "str",
        "storage_name": "str",
    }

    attribute_map = {
        "save_options": "SaveOptions",
        "filename": "Filename",
        "storage_name": "StorageName",
    }

    @staticmethod
    def get_swagger_types():
        return SaveOptionsData.swagger_types

    @staticmethod
    def get_attribute_map():
        return SaveOptionsData.attribute_map

    def __init__(self, save_options=None, filename=None, storage_name=None, **kw):
        """
        SaveOptionsData - a model defined in Swagger
        """
        self.container = {}
        self.container["save_options"] = None
        self.container["filename"] = None
        self.container["storage_name"] = None
        params = locals()
        self.save_options = save_options
        if "save_options" in params:
            self.save_options = params["save_options"]

        self.filename = filename
        if "filename" in params:
            self.filename = params["filename"]

        self.storage_name = storage_name
        if "storage_name" in params:
            self.storage_name = params["storage_name"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
