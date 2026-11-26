# coding: utf-8
"""
<copyright company="Aspose" file="RangeCopyRequest.py">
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


class RangeCopyRequest(object):
    """
    Indicates range copy request
    """

    swagger_types = {
        "operate": "str",
        "source": "Range",
        "target": "Range",
        "target_workbook": "str",
        "paste_options": "PasteOptions",
    }

    attribute_map = {
        "operate": "Operate",
        "source": "Source",
        "target": "Target",
        "target_workbook": "TargetWorkbook",
        "paste_options": "PasteOptions",
    }

    @staticmethod
    def get_swagger_types():
        return RangeCopyRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return RangeCopyRequest.attribute_map

    def __init__(
        self,
        operate=None,
        source=None,
        target=None,
        target_workbook=None,
        paste_options=None,
        **kw
    ):
        """
        RangeCopyRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["operate"] = None
        self.container["source"] = None
        self.container["target"] = None
        self.container["target_workbook"] = None
        self.container["paste_options"] = None
        params = locals()
        self.operate = operate
        if "operate" in params:
            self.operate = params["operate"]

        self.source = source
        if "source" in params:
            self.source = params["source"]

        self.target = target
        if "target" in params:
            self.target = params["target"]

        self.target_workbook = target_workbook
        if "target_workbook" in params:
            self.target_workbook = params["target_workbook"]

        self.paste_options = paste_options
        if "paste_options" in params:
            self.paste_options = params["paste_options"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
