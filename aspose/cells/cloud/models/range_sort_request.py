# coding: utf-8
"""
<copyright company="Aspose" file="RangeSortRequest.py">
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


class RangeSortRequest(object):
    """
    Indicates range sort request
    """

    swagger_types = {
        "data_sorter": "DataSorter",
        "cell_area": "Range",
    }

    attribute_map = {
        "data_sorter": "DataSorter",
        "cell_area": "CellArea",
    }

    @staticmethod
    def get_swagger_types():
        return RangeSortRequest.swagger_types

    @staticmethod
    def get_attribute_map():
        return RangeSortRequest.attribute_map

    def __init__(self, data_sorter=None, cell_area=None, **kw):
        """
        RangeSortRequest - a model defined in Swagger
        """
        self.container = {}
        self.container["data_sorter"] = None
        self.container["cell_area"] = None
        params = locals()
        self.data_sorter = data_sorter
        if "data_sorter" in params:
            self.data_sorter = params["data_sorter"]

        self.cell_area = cell_area
        if "cell_area" in params:
            self.cell_area = params["cell_area"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
