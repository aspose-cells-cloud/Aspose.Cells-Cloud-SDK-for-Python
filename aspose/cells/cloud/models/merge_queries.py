# coding: utf-8
"""
<copyright company="Aspose" file="MergeQueries.py">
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
from .applied_operate import AppliedOperate


class MergeQueries(AppliedOperate):
    """
    Represents merge quesies.
    """

    swagger_types = {
        "data_query_name_a": "str",
        "data_a_index_field": "str",
        "data_query_name_b": "str",
        "data_b_index_field": "str",
        "join_type": "str",
        "applied_operate_type": "str",
    }

    attribute_map = {
        "data_query_name_a": "DataQueryNameA",
        "data_a_index_field": "DataAIndexField",
        "data_query_name_b": "DataQueryNameB",
        "data_b_index_field": "DataBIndexField",
        "join_type": "JoinType",
        "applied_operate_type": "AppliedOperateType",
    }

    @staticmethod
    def get_swagger_types():
        return MergeQueries.swagger_types

    @staticmethod
    def get_attribute_map():
        return MergeQueries.attribute_map

    def __init__(
        self,
        data_query_name_a=None,
        data_a_index_field=None,
        data_query_name_b=None,
        data_b_index_field=None,
        join_type=None,
        applied_operate_type=None,
        **kw
    ):
        """
        MergeQueries - a model defined in Swagger
        """
        self.container = {}
        self.container["data_query_name_a"] = None
        self.container["data_a_index_field"] = None
        self.container["data_query_name_b"] = None
        self.container["data_b_index_field"] = None
        self.container["join_type"] = None
        self.container["applied_operate_type"] = None
        params = locals()
        self.data_query_name_a = data_query_name_a
        if "data_query_name_a" in params:
            self.data_query_name_a = params["data_query_name_a"]

        self.data_a_index_field = data_a_index_field
        if "data_a_index_field" in params:
            self.data_a_index_field = params["data_a_index_field"]

        self.data_query_name_b = data_query_name_b
        if "data_query_name_b" in params:
            self.data_query_name_b = params["data_query_name_b"]

        self.data_b_index_field = data_b_index_field
        if "data_b_index_field" in params:
            self.data_b_index_field = params["data_b_index_field"]

        self.join_type = join_type
        if "join_type" in params:
            self.join_type = params["join_type"]

        self.applied_operate_type = applied_operate_type
        if "applied_operate_type" in params:
            self.applied_operate_type = params["applied_operate_type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
