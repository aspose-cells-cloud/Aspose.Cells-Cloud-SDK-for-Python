# coding: utf-8
"""
<copyright company="Aspose" file="Workbook.py">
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


class Workbook(object):
    """
    Represents a root object to create an Excel spreadsheet.
    """

    swagger_types = {
        "file_name": "str",
        "links": "list[Link]",
        "worksheets": "LinkElement",
        "default_style": "LinkElement",
        "document_properties": "LinkElement",
        "names": "LinkElement",
        "settings": "LinkElement",
        "is_write_protected": "str",
        "is_protected": "str",
        "is_encryption": "str",
        "password": "str",
    }

    attribute_map = {
        "file_name": "FileName",
        "links": "Links",
        "worksheets": "Worksheets",
        "default_style": "DefaultStyle",
        "document_properties": "DocumentProperties",
        "names": "Names",
        "settings": "Settings",
        "is_write_protected": "IsWriteProtected",
        "is_protected": "IsProtected",
        "is_encryption": "IsEncryption",
        "password": "Password",
    }

    @staticmethod
    def get_swagger_types():
        return Workbook.swagger_types

    @staticmethod
    def get_attribute_map():
        return Workbook.attribute_map

    def __init__(
        self,
        file_name=None,
        links=None,
        worksheets=None,
        default_style=None,
        document_properties=None,
        names=None,
        settings=None,
        is_write_protected=None,
        is_protected=None,
        is_encryption=None,
        password=None,
        **kw
    ):
        """
        Workbook - a model defined in Swagger
        """
        self.container = {}
        self.container["file_name"] = None
        self.container["links"] = None
        self.container["worksheets"] = None
        self.container["default_style"] = None
        self.container["document_properties"] = None
        self.container["names"] = None
        self.container["settings"] = None
        self.container["is_write_protected"] = None
        self.container["is_protected"] = None
        self.container["is_encryption"] = None
        self.container["password"] = None
        params = locals()
        self.file_name = file_name
        if "file_name" in params:
            self.file_name = params["file_name"]

        self.links = links
        if "links" in params:
            self.links = params["links"]

        self.worksheets = worksheets
        if "worksheets" in params:
            self.worksheets = params["worksheets"]

        self.default_style = default_style
        if "default_style" in params:
            self.default_style = params["default_style"]

        self.document_properties = document_properties
        if "document_properties" in params:
            self.document_properties = params["document_properties"]

        self.names = names
        if "names" in params:
            self.names = params["names"]

        self.settings = settings
        if "settings" in params:
            self.settings = params["settings"]

        self.is_write_protected = is_write_protected
        if "is_write_protected" in params:
            self.is_write_protected = params["is_write_protected"]

        self.is_protected = is_protected
        if "is_protected" in params:
            self.is_protected = params["is_protected"]

        self.is_encryption = is_encryption
        if "is_encryption" in params:
            self.is_encryption = params["is_encryption"]

        self.password = password
        if "password" in params:
            self.password = params["password"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
