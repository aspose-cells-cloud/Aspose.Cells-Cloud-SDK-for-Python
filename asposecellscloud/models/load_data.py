# coding: utf-8
"""
<copyright company="Aspose" file="LoadData.py">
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


class LoadData(object):
    """
    Loading data information.
    """

    swagger_types = {
        "load_to": "LoadTo",
        "data_query": "DataQuery",
    }

    attribute_map = {
        "load_to": "LoadTo",
        "data_query": "DataQuery",
    }

    @staticmethod
    def get_swagger_types():
        return LoadData.swagger_types

    @staticmethod
    def get_attribute_map():
        return LoadData.attribute_map

    def __init__(self, load_to=None, data_query=None, **kw):
        """
        LoadData - a model defined in Swagger
        """
        self.container = {}
        self.container["load_to"] = None
        self.container["data_query"] = None
        params = locals()
        self.load_to = load_to
        if "load_to" in params:
            self.load_to = params["load_to"]

        self.data_query = data_query
        if "data_query" in params:
            self.data_query = params["data_query"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
