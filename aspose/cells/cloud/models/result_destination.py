# coding: utf-8
"""
<copyright company="Aspose" file="ResultDestination.py">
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


class ResultDestination(object):
    """
    Represents result destination.
    """

    swagger_types = {
        "destination_type": "str",
        "input_file": "str",
        "output_file": "str",
    }

    attribute_map = {
        "destination_type": "DestinationType",
        "input_file": "InputFile",
        "output_file": "OutputFile",
    }

    @staticmethod
    def get_swagger_types():
        return ResultDestination.swagger_types

    @staticmethod
    def get_attribute_map():
        return ResultDestination.attribute_map

    def __init__(self, destination_type=None, input_file=None, output_file=None, **kw):
        """
        ResultDestination - a model defined in Swagger
        """
        self.container = {}
        self.container["destination_type"] = None
        self.container["input_file"] = None
        self.container["output_file"] = None
        params = locals()
        self.destination_type = destination_type
        if "destination_type" in params:
            self.destination_type = params["destination_type"]

        self.input_file = input_file
        if "input_file" in params:
            self.input_file = params["input_file"]

        self.output_file = output_file
        if "output_file" in params:
            self.output_file = params["output_file"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
