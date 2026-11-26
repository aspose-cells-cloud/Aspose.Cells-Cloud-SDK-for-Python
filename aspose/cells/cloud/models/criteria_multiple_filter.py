# coding: utf-8
"""
<copyright company="Aspose" file="CriteriaMultipleFilter.py">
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
from .multiple_filter import MultipleFilter


class CriteriaMultipleFilter(MultipleFilter):
    """
    1. Collaboration: Students will have the opportunity to work together on group projects and
    assignments.             2. Critical Thinking: Students will be encouraged to analyze,
    evaluate, and interpret information in a meaningful way.             3. Hands-on Learning:
    Students will participate in experiential activities to apply theoretical knowledge in
    practical settings.             4. Technology Integration: Students will utilize various
    digital tools and platforms to enhance their learning experience.             5.
    Communication Skills: Students will develop effective verbal and written communication
    skills through presentations and written assignments.
    """

    swagger_types = {
        "criteria": "str",
    }

    attribute_map = {
        "criteria": "Criteria",
    }

    @staticmethod
    def get_swagger_types():
        return CriteriaMultipleFilter.swagger_types

    @staticmethod
    def get_attribute_map():
        return CriteriaMultipleFilter.attribute_map

    def __init__(self, criteria=None, **kw):
        """
        CriteriaMultipleFilter - a model defined in Swagger
        """
        self.container = {}
        self.container["criteria"] = None
        params = locals()
        self.criteria = criteria
        if "criteria" in params:
            self.criteria = params["criteria"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
