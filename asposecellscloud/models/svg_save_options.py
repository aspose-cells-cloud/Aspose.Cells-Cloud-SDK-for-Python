# coding: utf-8
"""
<copyright company="Aspose" file="SvgSaveOptions.py">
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


class SvgSaveOptions(SaveOptions):
    """
    Represents the options of saving .svg file.
    """

    swagger_types = {
        "sheet_index": "int",
        "chart_image_type": "str",
        "embeded_image_name_in_svg": "str",
        "horizontal_resolution": "int",
        "image_format": "str",
        "is_cell_auto_fit": "bool",
        "one_page_per_sheet": "bool",
        "only_area": "bool",
        "printing_page": "str",
        "print_with_status_dialog": "bool",
        "quality": "int",
        "tiff_compression": "str",
        "vertical_resolution": "int",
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
        "sheet_index": "SheetIndex",
        "chart_image_type": "ChartImageType",
        "embeded_image_name_in_svg": "EmbededImageNameInSvg",
        "horizontal_resolution": "HorizontalResolution",
        "image_format": "ImageFormat",
        "is_cell_auto_fit": "IsCellAutoFit",
        "one_page_per_sheet": "OnePagePerSheet",
        "only_area": "OnlyArea",
        "printing_page": "PrintingPage",
        "print_with_status_dialog": "PrintWithStatusDialog",
        "quality": "Quality",
        "tiff_compression": "TiffCompression",
        "vertical_resolution": "VerticalResolution",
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
        return SvgSaveOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return SvgSaveOptions.attribute_map

    def __init__(
        self,
        sheet_index=None,
        chart_image_type=None,
        embeded_image_name_in_svg=None,
        horizontal_resolution=None,
        image_format=None,
        is_cell_auto_fit=None,
        one_page_per_sheet=None,
        only_area=None,
        printing_page=None,
        print_with_status_dialog=None,
        quality=None,
        tiff_compression=None,
        vertical_resolution=None,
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
        SvgSaveOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["sheet_index"] = None
        self.container["chart_image_type"] = None
        self.container["embeded_image_name_in_svg"] = None
        self.container["horizontal_resolution"] = None
        self.container["image_format"] = None
        self.container["is_cell_auto_fit"] = None
        self.container["one_page_per_sheet"] = None
        self.container["only_area"] = None
        self.container["printing_page"] = None
        self.container["print_with_status_dialog"] = None
        self.container["quality"] = None
        self.container["tiff_compression"] = None
        self.container["vertical_resolution"] = None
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
        self.sheet_index = sheet_index
        if "sheet_index" in params:
            self.sheet_index = params["sheet_index"]

        self.chart_image_type = chart_image_type
        if "chart_image_type" in params:
            self.chart_image_type = params["chart_image_type"]

        self.embeded_image_name_in_svg = embeded_image_name_in_svg
        if "embeded_image_name_in_svg" in params:
            self.embeded_image_name_in_svg = params["embeded_image_name_in_svg"]

        self.horizontal_resolution = horizontal_resolution
        if "horizontal_resolution" in params:
            self.horizontal_resolution = params["horizontal_resolution"]

        self.image_format = image_format
        if "image_format" in params:
            self.image_format = params["image_format"]

        self.is_cell_auto_fit = is_cell_auto_fit
        if "is_cell_auto_fit" in params:
            self.is_cell_auto_fit = params["is_cell_auto_fit"]

        self.one_page_per_sheet = one_page_per_sheet
        if "one_page_per_sheet" in params:
            self.one_page_per_sheet = params["one_page_per_sheet"]

        self.only_area = only_area
        if "only_area" in params:
            self.only_area = params["only_area"]

        self.printing_page = printing_page
        if "printing_page" in params:
            self.printing_page = params["printing_page"]

        self.print_with_status_dialog = print_with_status_dialog
        if "print_with_status_dialog" in params:
            self.print_with_status_dialog = params["print_with_status_dialog"]

        self.quality = quality
        if "quality" in params:
            self.quality = params["quality"]

        self.tiff_compression = tiff_compression
        if "tiff_compression" in params:
            self.tiff_compression = params["tiff_compression"]

        self.vertical_resolution = vertical_resolution
        if "vertical_resolution" in params:
            self.vertical_resolution = params["vertical_resolution"]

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
