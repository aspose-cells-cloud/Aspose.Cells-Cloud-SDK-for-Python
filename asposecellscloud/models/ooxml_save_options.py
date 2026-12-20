# coding: utf-8
"""
<copyright company="Aspose" file="OoxmlSaveOptions.py">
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


class OoxmlSaveOptions(SaveOptions):
    """
    Represents options of saving ooxml file.
    """

    swagger_types = {
        "export_cell_name": "bool",
        "update_zoom": "bool",
        "enable_zip64": "bool",
        "embed_ooxml_as_ole_object": "bool",
        "compression_type": "str",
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
        "export_cell_name": "ExportCellName",
        "update_zoom": "UpdateZoom",
        "enable_zip64": "EnableZip64",
        "embed_ooxml_as_ole_object": "EmbedOoxmlAsOleObject",
        "compression_type": "CompressionType",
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
        return OoxmlSaveOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return OoxmlSaveOptions.attribute_map

    def __init__(
        self,
        export_cell_name=None,
        update_zoom=None,
        enable_zip64=None,
        embed_ooxml_as_ole_object=None,
        compression_type=None,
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
        OoxmlSaveOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["export_cell_name"] = None
        self.container["update_zoom"] = None
        self.container["enable_zip64"] = None
        self.container["embed_ooxml_as_ole_object"] = None
        self.container["compression_type"] = None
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
        self.export_cell_name = export_cell_name
        if "export_cell_name" in params:
            self.export_cell_name = params["export_cell_name"]

        self.update_zoom = update_zoom
        if "update_zoom" in params:
            self.update_zoom = params["update_zoom"]

        self.enable_zip64 = enable_zip64
        if "enable_zip64" in params:
            self.enable_zip64 = params["enable_zip64"]

        self.embed_ooxml_as_ole_object = embed_ooxml_as_ole_object
        if "embed_ooxml_as_ole_object" in params:
            self.embed_ooxml_as_ole_object = params["embed_ooxml_as_ole_object"]

        self.compression_type = compression_type
        if "compression_type" in params:
            self.compression_type = params["compression_type"]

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
