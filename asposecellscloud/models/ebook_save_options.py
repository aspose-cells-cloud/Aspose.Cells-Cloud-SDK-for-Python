# coding: utf-8
"""
<copyright company="Aspose" file="EbookSaveOptions.py">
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
from .html_save_options import HtmlSaveOptions


class EbookSaveOptions(HtmlSaveOptions):
    """
    Represents options of saving an ebook file (e.g. EPUB, MOBI). Inherits HTML export options
    to generate the ebook content.
    """

    swagger_types = {
        "export_page_headers": "bool",
        "export_page_footers": "bool",
        "export_row_column_headings": "bool",
        "show_all_sheets": "bool",
        "image_options": "ImageOrPrintOptions",
        "save_as_single_file": "bool",
        "export_hidden_worksheet": "bool",
        "export_grid_lines": "bool",
        "presentation_preference": "bool",
        "cell_css_prefix": "str",
        "table_css_id": "str",
        "is_full_path_link": "bool",
        "export_worksheet_css_separately": "bool",
        "export_similar_border_style": "bool",
        "merge_empty_td_forcely": "bool",
        "export_cell_coordinate": "bool",
        "export_extra_headings": "bool",
        "export_headings": "bool",
        "export_formula": "bool",
        "add_tooltip_text": "bool",
        "export_bogus_row_data": "bool",
        "exclude_unused_styles": "bool",
        "export_document_properties": "bool",
        "export_worksheet_properties": "bool",
        "export_workbook_properties": "bool",
        "export_frame_scripts_and_properties": "bool",
        "attached_files_directory": "str",
        "attached_files_url_prefix": "str",
        "encoding": "str",
        "export_active_worksheet_only": "bool",
        "export_chart_image_format": "str",
        "export_images_as_base64": "bool",
        "hidden_col_display_type": "str",
        "hidden_row_display_type": "str",
        "html_cross_string_type": "str",
        "is_exp_image_to_temp_dir": "bool",
        "page_title": "str",
        "parse_html_tag_in_cell": "bool",
        "cell_name_attribute": "str",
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
        "export_page_headers": "ExportPageHeaders",
        "export_page_footers": "ExportPageFooters",
        "export_row_column_headings": "ExportRowColumnHeadings",
        "show_all_sheets": "ShowAllSheets",
        "image_options": "ImageOptions",
        "save_as_single_file": "SaveAsSingleFile",
        "export_hidden_worksheet": "ExportHiddenWorksheet",
        "export_grid_lines": "ExportGridLines",
        "presentation_preference": "PresentationPreference",
        "cell_css_prefix": "CellCssPrefix",
        "table_css_id": "TableCssId",
        "is_full_path_link": "IsFullPathLink",
        "export_worksheet_css_separately": "ExportWorksheetCSSSeparately",
        "export_similar_border_style": "ExportSimilarBorderStyle",
        "merge_empty_td_forcely": "MergeEmptyTdForcely",
        "export_cell_coordinate": "ExportCellCoordinate",
        "export_extra_headings": "ExportExtraHeadings",
        "export_headings": "ExportHeadings",
        "export_formula": "ExportFormula",
        "add_tooltip_text": "AddTooltipText",
        "export_bogus_row_data": "ExportBogusRowData",
        "exclude_unused_styles": "ExcludeUnusedStyles",
        "export_document_properties": "ExportDocumentProperties",
        "export_worksheet_properties": "ExportWorksheetProperties",
        "export_workbook_properties": "ExportWorkbookProperties",
        "export_frame_scripts_and_properties": "ExportFrameScriptsAndProperties",
        "attached_files_directory": "AttachedFilesDirectory",
        "attached_files_url_prefix": "AttachedFilesUrlPrefix",
        "encoding": "Encoding",
        "export_active_worksheet_only": "ExportActiveWorksheetOnly",
        "export_chart_image_format": "ExportChartImageFormat",
        "export_images_as_base64": "ExportImagesAsBase64",
        "hidden_col_display_type": "HiddenColDisplayType",
        "hidden_row_display_type": "HiddenRowDisplayType",
        "html_cross_string_type": "HtmlCrossStringType",
        "is_exp_image_to_temp_dir": "IsExpImageToTempDir",
        "page_title": "PageTitle",
        "parse_html_tag_in_cell": "ParseHtmlTagInCell",
        "cell_name_attribute": "CellNameAttribute",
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
        return EbookSaveOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return EbookSaveOptions.attribute_map

    def __init__(
        self,
        export_page_headers=None,
        export_page_footers=None,
        export_row_column_headings=None,
        show_all_sheets=None,
        image_options=None,
        save_as_single_file=None,
        export_hidden_worksheet=None,
        export_grid_lines=None,
        presentation_preference=None,
        cell_css_prefix=None,
        table_css_id=None,
        is_full_path_link=None,
        export_worksheet_css_separately=None,
        export_similar_border_style=None,
        merge_empty_td_forcely=None,
        export_cell_coordinate=None,
        export_extra_headings=None,
        export_headings=None,
        export_formula=None,
        add_tooltip_text=None,
        export_bogus_row_data=None,
        exclude_unused_styles=None,
        export_document_properties=None,
        export_worksheet_properties=None,
        export_workbook_properties=None,
        export_frame_scripts_and_properties=None,
        attached_files_directory=None,
        attached_files_url_prefix=None,
        encoding=None,
        export_active_worksheet_only=None,
        export_chart_image_format=None,
        export_images_as_base64=None,
        hidden_col_display_type=None,
        hidden_row_display_type=None,
        html_cross_string_type=None,
        is_exp_image_to_temp_dir=None,
        page_title=None,
        parse_html_tag_in_cell=None,
        cell_name_attribute=None,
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
        EbookSaveOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["export_page_headers"] = None
        self.container["export_page_footers"] = None
        self.container["export_row_column_headings"] = None
        self.container["show_all_sheets"] = None
        self.container["image_options"] = None
        self.container["save_as_single_file"] = None
        self.container["export_hidden_worksheet"] = None
        self.container["export_grid_lines"] = None
        self.container["presentation_preference"] = None
        self.container["cell_css_prefix"] = None
        self.container["table_css_id"] = None
        self.container["is_full_path_link"] = None
        self.container["export_worksheet_css_separately"] = None
        self.container["export_similar_border_style"] = None
        self.container["merge_empty_td_forcely"] = None
        self.container["export_cell_coordinate"] = None
        self.container["export_extra_headings"] = None
        self.container["export_headings"] = None
        self.container["export_formula"] = None
        self.container["add_tooltip_text"] = None
        self.container["export_bogus_row_data"] = None
        self.container["exclude_unused_styles"] = None
        self.container["export_document_properties"] = None
        self.container["export_worksheet_properties"] = None
        self.container["export_workbook_properties"] = None
        self.container["export_frame_scripts_and_properties"] = None
        self.container["attached_files_directory"] = None
        self.container["attached_files_url_prefix"] = None
        self.container["encoding"] = None
        self.container["export_active_worksheet_only"] = None
        self.container["export_chart_image_format"] = None
        self.container["export_images_as_base64"] = None
        self.container["hidden_col_display_type"] = None
        self.container["hidden_row_display_type"] = None
        self.container["html_cross_string_type"] = None
        self.container["is_exp_image_to_temp_dir"] = None
        self.container["page_title"] = None
        self.container["parse_html_tag_in_cell"] = None
        self.container["cell_name_attribute"] = None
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
        self.export_page_headers = export_page_headers
        if "export_page_headers" in params:
            self.export_page_headers = params["export_page_headers"]

        self.export_page_footers = export_page_footers
        if "export_page_footers" in params:
            self.export_page_footers = params["export_page_footers"]

        self.export_row_column_headings = export_row_column_headings
        if "export_row_column_headings" in params:
            self.export_row_column_headings = params["export_row_column_headings"]

        self.show_all_sheets = show_all_sheets
        if "show_all_sheets" in params:
            self.show_all_sheets = params["show_all_sheets"]

        self.image_options = image_options
        if "image_options" in params:
            self.image_options = params["image_options"]

        self.save_as_single_file = save_as_single_file
        if "save_as_single_file" in params:
            self.save_as_single_file = params["save_as_single_file"]

        self.export_hidden_worksheet = export_hidden_worksheet
        if "export_hidden_worksheet" in params:
            self.export_hidden_worksheet = params["export_hidden_worksheet"]

        self.export_grid_lines = export_grid_lines
        if "export_grid_lines" in params:
            self.export_grid_lines = params["export_grid_lines"]

        self.presentation_preference = presentation_preference
        if "presentation_preference" in params:
            self.presentation_preference = params["presentation_preference"]

        self.cell_css_prefix = cell_css_prefix
        if "cell_css_prefix" in params:
            self.cell_css_prefix = params["cell_css_prefix"]

        self.table_css_id = table_css_id
        if "table_css_id" in params:
            self.table_css_id = params["table_css_id"]

        self.is_full_path_link = is_full_path_link
        if "is_full_path_link" in params:
            self.is_full_path_link = params["is_full_path_link"]

        self.export_worksheet_css_separately = export_worksheet_css_separately
        if "export_worksheet_css_separately" in params:
            self.export_worksheet_css_separately = params[
                "export_worksheet_css_separately"
            ]

        self.export_similar_border_style = export_similar_border_style
        if "export_similar_border_style" in params:
            self.export_similar_border_style = params["export_similar_border_style"]

        self.merge_empty_td_forcely = merge_empty_td_forcely
        if "merge_empty_td_forcely" in params:
            self.merge_empty_td_forcely = params["merge_empty_td_forcely"]

        self.export_cell_coordinate = export_cell_coordinate
        if "export_cell_coordinate" in params:
            self.export_cell_coordinate = params["export_cell_coordinate"]

        self.export_extra_headings = export_extra_headings
        if "export_extra_headings" in params:
            self.export_extra_headings = params["export_extra_headings"]

        self.export_headings = export_headings
        if "export_headings" in params:
            self.export_headings = params["export_headings"]

        self.export_formula = export_formula
        if "export_formula" in params:
            self.export_formula = params["export_formula"]

        self.add_tooltip_text = add_tooltip_text
        if "add_tooltip_text" in params:
            self.add_tooltip_text = params["add_tooltip_text"]

        self.export_bogus_row_data = export_bogus_row_data
        if "export_bogus_row_data" in params:
            self.export_bogus_row_data = params["export_bogus_row_data"]

        self.exclude_unused_styles = exclude_unused_styles
        if "exclude_unused_styles" in params:
            self.exclude_unused_styles = params["exclude_unused_styles"]

        self.export_document_properties = export_document_properties
        if "export_document_properties" in params:
            self.export_document_properties = params["export_document_properties"]

        self.export_worksheet_properties = export_worksheet_properties
        if "export_worksheet_properties" in params:
            self.export_worksheet_properties = params["export_worksheet_properties"]

        self.export_workbook_properties = export_workbook_properties
        if "export_workbook_properties" in params:
            self.export_workbook_properties = params["export_workbook_properties"]

        self.export_frame_scripts_and_properties = export_frame_scripts_and_properties
        if "export_frame_scripts_and_properties" in params:
            self.export_frame_scripts_and_properties = params[
                "export_frame_scripts_and_properties"
            ]

        self.attached_files_directory = attached_files_directory
        if "attached_files_directory" in params:
            self.attached_files_directory = params["attached_files_directory"]

        self.attached_files_url_prefix = attached_files_url_prefix
        if "attached_files_url_prefix" in params:
            self.attached_files_url_prefix = params["attached_files_url_prefix"]

        self.encoding = encoding
        if "encoding" in params:
            self.encoding = params["encoding"]

        self.export_active_worksheet_only = export_active_worksheet_only
        if "export_active_worksheet_only" in params:
            self.export_active_worksheet_only = params["export_active_worksheet_only"]

        self.export_chart_image_format = export_chart_image_format
        if "export_chart_image_format" in params:
            self.export_chart_image_format = params["export_chart_image_format"]

        self.export_images_as_base64 = export_images_as_base64
        if "export_images_as_base64" in params:
            self.export_images_as_base64 = params["export_images_as_base64"]

        self.hidden_col_display_type = hidden_col_display_type
        if "hidden_col_display_type" in params:
            self.hidden_col_display_type = params["hidden_col_display_type"]

        self.hidden_row_display_type = hidden_row_display_type
        if "hidden_row_display_type" in params:
            self.hidden_row_display_type = params["hidden_row_display_type"]

        self.html_cross_string_type = html_cross_string_type
        if "html_cross_string_type" in params:
            self.html_cross_string_type = params["html_cross_string_type"]

        self.is_exp_image_to_temp_dir = is_exp_image_to_temp_dir
        if "is_exp_image_to_temp_dir" in params:
            self.is_exp_image_to_temp_dir = params["is_exp_image_to_temp_dir"]

        self.page_title = page_title
        if "page_title" in params:
            self.page_title = params["page_title"]

        self.parse_html_tag_in_cell = parse_html_tag_in_cell
        if "parse_html_tag_in_cell" in params:
            self.parse_html_tag_in_cell = params["parse_html_tag_in_cell"]

        self.cell_name_attribute = cell_name_attribute
        if "cell_name_attribute" in params:
            self.cell_name_attribute = params["cell_name_attribute"]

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
