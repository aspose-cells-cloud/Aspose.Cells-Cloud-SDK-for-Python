# coding: utf-8
"""
<copyright company="Aspose" file="PageSection.py">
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


class PageSection(object):
    """
    Class summary: Includes interactive discussions, group projects, guest speakers, and
    practical applications of course material.
    """

    swagger_types = {
        "section": "int",
        "context": "str",
        "picture": "str",
        "fisrt_page_context": "str",
        "even_page_context": "str",
    }

    attribute_map = {
        "section": "Section",
        "context": "Context",
        "picture": "Picture",
        "fisrt_page_context": "FisrtPageContext",
        "even_page_context": "EvenPageContext",
    }

    @staticmethod
    def get_swagger_types():
        return PageSection.swagger_types

    @staticmethod
    def get_attribute_map():
        return PageSection.attribute_map

    def __init__(
        self,
        section=None,
        context=None,
        picture=None,
        fisrt_page_context=None,
        even_page_context=None,
        **kw
    ):
        """
        PageSection - a model defined in Swagger
        """
        self.container = {}
        self.container["section"] = None
        self.container["context"] = None
        self.container["picture"] = None
        self.container["fisrt_page_context"] = None
        self.container["even_page_context"] = None
        params = locals()
        self.section = section
        if "section" in params:
            self.section = params["section"]

        self.context = context
        if "context" in params:
            self.context = params["context"]

        self.picture = picture
        if "picture" in params:
            self.picture = params["picture"]

        self.fisrt_page_context = fisrt_page_context
        if "fisrt_page_context" in params:
            self.fisrt_page_context = params["fisrt_page_context"]

        self.even_page_context = even_page_context
        if "even_page_context" in params:
            self.even_page_context = params["even_page_context"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
