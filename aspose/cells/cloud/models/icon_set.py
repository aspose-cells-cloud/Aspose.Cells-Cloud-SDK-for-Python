# coding: utf-8
"""
<copyright company="Aspose" file="IconSet.py">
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


class IconSet(object):
    """
    Describe the IconSet conditional formatting rule. This conditional formatting     rule
    applies icons to cells according to their values.
    """

    swagger_types = {
        "cf_icons": "list[ConditionalFormattingIcon]",
        "cfvos": "list[ConditionalFormattingValue]",
        "is_custom": "bool",
        "reverse": "bool",
        "show_value": "bool",
        "icon_set_type": "str",
    }

    attribute_map = {
        "cf_icons": "CfIcons",
        "cfvos": "Cfvos",
        "is_custom": "IsCustom",
        "reverse": "Reverse",
        "show_value": "ShowValue",
        "icon_set_type": "IconSetType",
    }

    @staticmethod
    def get_swagger_types():
        return IconSet.swagger_types

    @staticmethod
    def get_attribute_map():
        return IconSet.attribute_map

    def __init__(
        self,
        cf_icons=None,
        cfvos=None,
        is_custom=None,
        reverse=None,
        show_value=None,
        icon_set_type=None,
        **kw
    ):
        """
        IconSet - a model defined in Swagger
        """
        self.container = {}
        self.container["cf_icons"] = None
        self.container["cfvos"] = None
        self.container["is_custom"] = None
        self.container["reverse"] = None
        self.container["show_value"] = None
        self.container["icon_set_type"] = None
        params = locals()
        self.cf_icons = cf_icons
        if "cf_icons" in params:
            self.cf_icons = params["cf_icons"]

        self.cfvos = cfvos
        if "cfvos" in params:
            self.cfvos = params["cfvos"]

        self.is_custom = is_custom
        if "is_custom" in params:
            self.is_custom = params["is_custom"]

        self.reverse = reverse
        if "reverse" in params:
            self.reverse = params["reverse"]

        self.show_value = show_value
        if "show_value" in params:
            self.show_value = params["show_value"]

        self.icon_set_type = icon_set_type
        if "icon_set_type" in params:
            self.icon_set_type = params["icon_set_type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
