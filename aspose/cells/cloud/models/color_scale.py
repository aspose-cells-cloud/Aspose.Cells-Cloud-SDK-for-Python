# coding: utf-8
"""
<copyright company="Aspose" file="ColorScale.py">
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


class ColorScale(object):
    """
    Describe the ColorScale conditional formatting rule. This conditional formatting    rule
    creates a gradated color scale on the cells.
    """

    swagger_types = {
        "max_cfvo": "ConditionalFormattingValue",
        "max_color": "Color",
        "mid_cfvo": "ConditionalFormattingValue",
        "mid_color": "Color",
        "min_cfvo": "ConditionalFormattingValue",
        "min_color": "Color",
    }

    attribute_map = {
        "max_cfvo": "MaxCfvo",
        "max_color": "MaxColor",
        "mid_cfvo": "MidCfvo",
        "mid_color": "MidColor",
        "min_cfvo": "MinCfvo",
        "min_color": "MinColor",
    }

    @staticmethod
    def get_swagger_types():
        return ColorScale.swagger_types

    @staticmethod
    def get_attribute_map():
        return ColorScale.attribute_map

    def __init__(
        self,
        max_cfvo=None,
        max_color=None,
        mid_cfvo=None,
        mid_color=None,
        min_cfvo=None,
        min_color=None,
        **kw
    ):
        """
        ColorScale - a model defined in Swagger
        """
        self.container = {}
        self.container["max_cfvo"] = None
        self.container["max_color"] = None
        self.container["mid_cfvo"] = None
        self.container["mid_color"] = None
        self.container["min_cfvo"] = None
        self.container["min_color"] = None
        params = locals()
        self.max_cfvo = max_cfvo
        if "max_cfvo" in params:
            self.max_cfvo = params["max_cfvo"]

        self.max_color = max_color
        if "max_color" in params:
            self.max_color = params["max_color"]

        self.mid_cfvo = mid_cfvo
        if "mid_cfvo" in params:
            self.mid_cfvo = params["mid_cfvo"]

        self.mid_color = mid_color
        if "mid_color" in params:
            self.mid_color = params["mid_color"]

        self.min_cfvo = min_cfvo
        if "min_cfvo" in params:
            self.min_cfvo = params["min_cfvo"]

        self.min_color = min_color
        if "min_color" in params:
            self.min_color = params["min_color"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
