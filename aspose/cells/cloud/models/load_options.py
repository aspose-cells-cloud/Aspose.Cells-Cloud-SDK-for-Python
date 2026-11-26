# coding: utf-8
"""
<copyright company="Aspose" file="LoadOptions.py">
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


class LoadOptions(object):
    """
    Represents the options of loading the file.
    """

    swagger_types = {
        "convert_numeric_data": "str",
        "interrupt_monitor": "str",
        "language_code": "str",
        "load_data_options": "str",
        "load_format": "str",
        "only_load_document_properties": "str",
        "parsing_formula_on_open": "str",
        "password": "str",
        "region": "str",
        "standard_font": "str",
        "standard_font_size": "float",
    }

    attribute_map = {
        "convert_numeric_data": "ConvertNumericData",
        "interrupt_monitor": "InterruptMonitor",
        "language_code": "LanguageCode",
        "load_data_options": "LoadDataOptions",
        "load_format": "LoadFormat",
        "only_load_document_properties": "OnlyLoadDocumentProperties",
        "parsing_formula_on_open": "ParsingFormulaOnOpen",
        "password": "Password",
        "region": "Region",
        "standard_font": "StandardFont",
        "standard_font_size": "StandardFontSize",
    }

    @staticmethod
    def get_swagger_types():
        return LoadOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return LoadOptions.attribute_map

    def __init__(
        self,
        convert_numeric_data=None,
        interrupt_monitor=None,
        language_code=None,
        load_data_options=None,
        load_format=None,
        only_load_document_properties=None,
        parsing_formula_on_open=None,
        password=None,
        region=None,
        standard_font=None,
        standard_font_size=None,
        **kw
    ):
        """
        LoadOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["convert_numeric_data"] = None
        self.container["interrupt_monitor"] = None
        self.container["language_code"] = None
        self.container["load_data_options"] = None
        self.container["load_format"] = None
        self.container["only_load_document_properties"] = None
        self.container["parsing_formula_on_open"] = None
        self.container["password"] = None
        self.container["region"] = None
        self.container["standard_font"] = None
        self.container["standard_font_size"] = None
        params = locals()
        self.convert_numeric_data = convert_numeric_data
        if "convert_numeric_data" in params:
            self.convert_numeric_data = params["convert_numeric_data"]

        self.interrupt_monitor = interrupt_monitor
        if "interrupt_monitor" in params:
            self.interrupt_monitor = params["interrupt_monitor"]

        self.language_code = language_code
        if "language_code" in params:
            self.language_code = params["language_code"]

        self.load_data_options = load_data_options
        if "load_data_options" in params:
            self.load_data_options = params["load_data_options"]

        self.load_format = load_format
        if "load_format" in params:
            self.load_format = params["load_format"]

        self.only_load_document_properties = only_load_document_properties
        if "only_load_document_properties" in params:
            self.only_load_document_properties = params["only_load_document_properties"]

        self.parsing_formula_on_open = parsing_formula_on_open
        if "parsing_formula_on_open" in params:
            self.parsing_formula_on_open = params["parsing_formula_on_open"]

        self.password = password
        if "password" in params:
            self.password = params["password"]

        self.region = region
        if "region" in params:
            self.region = params["region"]

        self.standard_font = standard_font
        if "standard_font" in params:
            self.standard_font = params["standard_font"]

        self.standard_font_size = standard_font_size
        if "standard_font_size" in params:
            self.standard_font_size = params["standard_font_size"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
