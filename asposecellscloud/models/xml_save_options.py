# coding: utf-8
"""
<copyright company="Aspose" file="XmlSaveOptions.py">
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
from .save_options import SaveOptions


class XmlSaveOptions(SaveOptions):
    """
    Represents the options of saving an XML file.
    """

    swagger_types = {
        "sheet_indexes": "list[int]",
        "export_area": "CellArea",
        "has_header_row": "bool",
        "xml_map_name": "str",
        "sheet_name_as_element_name": "bool",
        "data_as_attribute": "bool",
        "save_format": "str",
        "cached_file_folder": "str",
        "clear_data": "bool",
        "create_directory": "bool",
        "enable_http_compression": "bool",
        "refresh_chart_cache": "bool",
        "sort_names": "bool",
        "validate_merged_areas": "bool",
        "merge_areas": "bool",
        "sort_external_names": "bool",
        "check_excel_restriction": "bool",
        "update_smart_art": "bool",
        "encrypt_document_properties": "bool",
    }

    attribute_map = {
        "sheet_indexes": "SheetIndexes",
        "export_area": "ExportArea",
        "has_header_row": "HasHeaderRow",
        "xml_map_name": "XmlMapName",
        "sheet_name_as_element_name": "SheetNameAsElementName",
        "data_as_attribute": "DataAsAttribute",
        "save_format": "SaveFormat",
        "cached_file_folder": "CachedFileFolder",
        "clear_data": "ClearData",
        "create_directory": "CreateDirectory",
        "enable_http_compression": "EnableHTTPCompression",
        "refresh_chart_cache": "RefreshChartCache",
        "sort_names": "SortNames",
        "validate_merged_areas": "ValidateMergedAreas",
        "merge_areas": "MergeAreas",
        "sort_external_names": "SortExternalNames",
        "check_excel_restriction": "CheckExcelRestriction",
        "update_smart_art": "UpdateSmartArt",
        "encrypt_document_properties": "EncryptDocumentProperties",
    }

    @staticmethod
    def get_swagger_types():
        return XmlSaveOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return XmlSaveOptions.attribute_map

    def __init__(
        self,
        sheet_indexes=None,
        export_area=None,
        has_header_row=None,
        xml_map_name=None,
        sheet_name_as_element_name=None,
        data_as_attribute=None,
        save_format=None,
        cached_file_folder=None,
        clear_data=None,
        create_directory=None,
        enable_http_compression=None,
        refresh_chart_cache=None,
        sort_names=None,
        validate_merged_areas=None,
        merge_areas=None,
        sort_external_names=None,
        check_excel_restriction=None,
        update_smart_art=None,
        encrypt_document_properties=None,
        **kw
    ):
        """
        XmlSaveOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["sheet_indexes"] = None
        self.container["export_area"] = None
        self.container["has_header_row"] = None
        self.container["xml_map_name"] = None
        self.container["sheet_name_as_element_name"] = None
        self.container["data_as_attribute"] = None
        self.container["save_format"] = None
        self.container["cached_file_folder"] = None
        self.container["clear_data"] = None
        self.container["create_directory"] = None
        self.container["enable_http_compression"] = None
        self.container["refresh_chart_cache"] = None
        self.container["sort_names"] = None
        self.container["validate_merged_areas"] = None
        self.container["merge_areas"] = None
        self.container["sort_external_names"] = None
        self.container["check_excel_restriction"] = None
        self.container["update_smart_art"] = None
        self.container["encrypt_document_properties"] = None
        params = locals()
        self.sheet_indexes = sheet_indexes
        if "sheet_indexes" in params:
            self.sheet_indexes = params["sheet_indexes"]

        self.export_area = export_area
        if "export_area" in params:
            self.export_area = params["export_area"]

        self.has_header_row = has_header_row
        if "has_header_row" in params:
            self.has_header_row = params["has_header_row"]

        self.xml_map_name = xml_map_name
        if "xml_map_name" in params:
            self.xml_map_name = params["xml_map_name"]

        self.sheet_name_as_element_name = sheet_name_as_element_name
        if "sheet_name_as_element_name" in params:
            self.sheet_name_as_element_name = params["sheet_name_as_element_name"]

        self.data_as_attribute = data_as_attribute
        if "data_as_attribute" in params:
            self.data_as_attribute = params["data_as_attribute"]

        self.save_format = save_format
        if "save_format" in params:
            self.save_format = params["save_format"]

        self.cached_file_folder = cached_file_folder
        if "cached_file_folder" in params:
            self.cached_file_folder = params["cached_file_folder"]

        self.clear_data = clear_data
        if "clear_data" in params:
            self.clear_data = params["clear_data"]

        self.create_directory = create_directory
        if "create_directory" in params:
            self.create_directory = params["create_directory"]

        self.enable_http_compression = enable_http_compression
        if "enable_http_compression" in params:
            self.enable_http_compression = params["enable_http_compression"]

        self.refresh_chart_cache = refresh_chart_cache
        if "refresh_chart_cache" in params:
            self.refresh_chart_cache = params["refresh_chart_cache"]

        self.sort_names = sort_names
        if "sort_names" in params:
            self.sort_names = params["sort_names"]

        self.validate_merged_areas = validate_merged_areas
        if "validate_merged_areas" in params:
            self.validate_merged_areas = params["validate_merged_areas"]

        self.merge_areas = merge_areas
        if "merge_areas" in params:
            self.merge_areas = params["merge_areas"]

        self.sort_external_names = sort_external_names
        if "sort_external_names" in params:
            self.sort_external_names = params["sort_external_names"]

        self.check_excel_restriction = check_excel_restriction
        if "check_excel_restriction" in params:
            self.check_excel_restriction = params["check_excel_restriction"]

        self.update_smart_art = update_smart_art
        if "update_smart_art" in params:
            self.update_smart_art = params["update_smart_art"]

        self.encrypt_document_properties = encrypt_document_properties
        if "encrypt_document_properties" in params:
            self.encrypt_document_properties = params["encrypt_document_properties"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
