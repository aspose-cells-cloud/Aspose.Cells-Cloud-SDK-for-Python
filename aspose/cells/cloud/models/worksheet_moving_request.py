# coding: utf-8
"""
<copyright company="Aspose" file="WorksheetMovingRequest.py">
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


class WorksheetMovingRequest(object):
    """
    Used by workbook moving requests.
    """

    swagger_types = {
        "destination_worksheet": "str",
        "position": "str",
    }

    attribute_map = {
        "destination_worksheet": "DestinationWorksheet",
        "position": "Position",
    }

    @staticmethod
    def get_swagger_types():
        return WorksheetMovingRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return WorksheetMovingRequest.attribute_map

    def __init__(self, destination_worksheet=None, position=None, **kw):
        """
        WorksheetMovingRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["destination_worksheet"] = None
        self.container["position"] = None
        params = locals()
        self.destination_worksheet = destination_worksheet
        if "destination_worksheet" in params:
            self.destination_worksheet = params["destination_worksheet"]

        self.position = position
        if "position" in params:
            self.position = params["position"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
