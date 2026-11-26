# coding: utf-8
"""
<copyright company="Aspose" file="ImportXMLRequest.py">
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


class ImportXMLRequest(object):
    """
    Indicates import xml data request
    """

    swagger_types = {
        "xml_file_source": "DataSource",
        "import_position": "ImportPosition",
        "xml_content": "str",
    }

    attribute_map = {
        "xml_file_source": "XMLFileSource",
        "import_position": "ImportPosition",
        "xml_content": "XMLContent",
    }

    @staticmethod
    def get_swagger_types():
        return ImportXMLRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return ImportXMLRequest.attribute_map

    def __init__(
        self, xml_file_source=None, import_position=None, xml_content=None, **kw
    ):
        """
        ImportXMLRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["xml_file_source"] = None
        self.container["import_position"] = None
        self.container["xml_content"] = None
        params = locals()
        self.xml_file_source = xml_file_source
        if "xml_file_source" in params:
            self.xml_file_source = params["xml_file_source"]

        self.import_position = import_position
        if "import_position" in params:
            self.import_position = params["import_position"]

        self.xml_content = xml_content
        if "xml_content" in params:
            self.xml_content = params["xml_content"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
