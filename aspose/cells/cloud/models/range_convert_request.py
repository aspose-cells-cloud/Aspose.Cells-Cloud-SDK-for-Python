# coding: utf-8
"""
<copyright company="Aspose" file="RangeConvertRequest.py">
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


class RangeConvertRequest(object):
    """
    Indicates range copy request
    """

    swagger_types = {
        "source": "Range",
        "image_type": "str",
        "image_or_print_options": "ImageOrPrintOptions",
        "page_setup": "PageSetup",
    }

    attribute_map = {
        "source": "Source",
        "image_type": "ImageType",
        "image_or_print_options": "ImageOrPrintOptions",
        "page_setup": "PageSetup",
    }

    @staticmethod
    def get_swagger_types():
        return RangeConvertRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return RangeConvertRequest.attribute_map

    def __init__(
        self,
        source=None,
        image_type=None,
        image_or_print_options=None,
        page_setup=None,
        **kw
    ):
        """
        RangeConvertRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["source"] = None
        self.container["image_type"] = None
        self.container["image_or_print_options"] = None
        self.container["page_setup"] = None
        params = locals()
        self.source = source
        if "source" in params:
            self.source = params["source"]

        self.image_type = image_type
        if "image_type" in params:
            self.image_type = params["image_type"]

        self.image_or_print_options = image_or_print_options
        if "image_or_print_options" in params:
            self.image_or_print_options = params["image_or_print_options"]

        self.page_setup = page_setup
        if "page_setup" in params:
            self.page_setup = params["page_setup"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
