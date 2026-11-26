# coding: utf-8
"""
<copyright company="Aspose" file="XmlMap.py">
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


class XmlMap(object):
    """
    Represents Xml map information.
    """

    swagger_types = {
        "name": "str",
        "root_element_name": "str",
        "data_binding": "XmlDataBinding",
    }

    attribute_map = {
        "name": "Name",
        "root_element_name": "RootElementName",
        "data_binding": "DataBinding",
    }

    @staticmethod
    def get_swagger_types():
        return XmlMap.swagger_types

    @staticmethod
    def get_attribute_map():
        return XmlMap.attribute_map

    def __init__(self, name=None, root_element_name=None, data_binding=None, **kw):
        """
        XmlMap - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["root_element_name"] = None
        self.container["data_binding"] = None
        params = locals()
        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.root_element_name = root_element_name
        if "root_element_name" in params:
            self.root_element_name = params["root_element_name"]

        self.data_binding = data_binding
        if "data_binding" in params:
            self.data_binding = params["data_binding"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
