# coding: utf-8
"""
<copyright company="Aspose" file="BrokenLink.py">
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


class BrokenLink(object):
    """
    Represents a broken hyperlink found within a spreadsheet, including its location and target
    address.
    """

    swagger_types = {
        "filename": "str",
        "worksheet": "str",
        "position": "str",
        "link_address": "str",
    }

    attribute_map = {
        "filename": "Filename",
        "worksheet": "Worksheet",
        "position": "Position",
        "link_address": "LinkAddress",
    }

    @staticmethod
    def get_swagger_types():
        return BrokenLink.swagger_types

    @staticmethod
    def get_attribute_map():
        return BrokenLink.attribute_map

    def __init__(
        self, filename=None, worksheet=None, position=None, link_address=None, **kw
    ):
        """
        BrokenLink - a model defined in Swagger
        """
        self.container = {}
        self.container["filename"] = None
        self.container["worksheet"] = None
        self.container["position"] = None
        self.container["link_address"] = None
        params = locals()
        self.filename = filename
        if "filename" in params:
            self.filename = params["filename"]

        self.worksheet = worksheet
        if "worksheet" in params:
            self.worksheet = params["worksheet"]

        self.position = position
        if "position" in params:
            self.position = params["position"]

        self.link_address = link_address
        if "link_address" in params:
            self.link_address = params["link_address"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
