# coding: utf-8
"""
<copyright company="Aspose" file="CellsDocumentProperty.py">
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


class CellsDocumentProperty(object):
    """
    Cells document property.
    """

    swagger_types = {
        "name": "str",
        "value": "str",
        "is_linked_to_content": "str",
        "source": "str",
        "type": "str",
        "is_generated_name": "str",
    }

    attribute_map = {
        "name": "Name",
        "value": "Value",
        "is_linked_to_content": "IsLinkedToContent",
        "source": "Source",
        "type": "Type",
        "is_generated_name": "IsGeneratedName",
    }

    @staticmethod
    def get_swagger_types():
        return CellsDocumentProperty.swagger_types

    @staticmethod
    def get_attribute_map():
        return CellsDocumentProperty.attribute_map

    def __init__(
        self,
        name=None,
        value=None,
        is_linked_to_content=None,
        source=None,
        type=None,
        is_generated_name=None,
        **kw
    ):
        """
        CellsDocumentProperty - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["value"] = None
        self.container["is_linked_to_content"] = None
        self.container["source"] = None
        self.container["type"] = None
        self.container["is_generated_name"] = None
        params = locals()
        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.value = value
        if "value" in params:
            self.value = params["value"]

        self.is_linked_to_content = is_linked_to_content
        if "is_linked_to_content" in params:
            self.is_linked_to_content = params["is_linked_to_content"]

        self.source = source
        if "source" in params:
            self.source = params["source"]

        self.type = type
        if "type" in params:
            self.type = params["type"]

        self.is_generated_name = is_generated_name
        if "is_generated_name" in params:
            self.is_generated_name = params["is_generated_name"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
