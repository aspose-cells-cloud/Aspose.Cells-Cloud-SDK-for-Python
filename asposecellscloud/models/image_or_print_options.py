# coding: utf-8
"""
<copyright company="Aspose" file="ImageOrPrintOptions.py">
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


class ImageOrPrintOptions(object):
    """
    Allows to specify options when rendering worksheet to images, printing worksheet or
    rendering chart to image.
    """

    swagger_types = {
        "text_cross_type": "str",
        "gridline_type": "str",
        "output_blank_page_when_nothing_to_print": "bool",
        "check_workbook_default_font": "bool",
        "default_font": "str",
        "is_optimized": "bool",
        "page_count": "int",
        "page_index": "int",
        "is_font_substitution_char_granularity": "bool",
        "transparent": "bool",
        "only_area": "bool",
        "svg_fit_to_view_port": "bool",
        "embeded_image_name_in_svg": "str",
        "all_columns_in_one_page_per_sheet": "bool",
        "print_with_status_dialog": "bool",
        "horizontal_resolution": "int",
        "vertical_resolution": "int",
        "default_edit_language": "str",
        "tiff_color_depth": "str",
        "tiff_compression": "str",
        "printing_page": "str",
        "quality": "int",
        "image_type": "str",
        "one_page_per_sheet": "bool",
        "tiff_binarization_method": "str",
    }

    attribute_map = {
        "text_cross_type": "TextCrossType",
        "gridline_type": "GridlineType",
        "output_blank_page_when_nothing_to_print": "OutputBlankPageWhenNothingToPrint",
        "check_workbook_default_font": "CheckWorkbookDefaultFont",
        "default_font": "DefaultFont",
        "is_optimized": "IsOptimized",
        "page_count": "PageCount",
        "page_index": "PageIndex",
        "is_font_substitution_char_granularity": "IsFontSubstitutionCharGranularity",
        "transparent": "Transparent",
        "only_area": "OnlyArea",
        "svg_fit_to_view_port": "SVGFitToViewPort",
        "embeded_image_name_in_svg": "EmbededImageNameInSvg",
        "all_columns_in_one_page_per_sheet": "AllColumnsInOnePagePerSheet",
        "print_with_status_dialog": "PrintWithStatusDialog",
        "horizontal_resolution": "HorizontalResolution",
        "vertical_resolution": "VerticalResolution",
        "default_edit_language": "DefaultEditLanguage",
        "tiff_color_depth": "TiffColorDepth",
        "tiff_compression": "TiffCompression",
        "printing_page": "PrintingPage",
        "quality": "Quality",
        "image_type": "ImageType",
        "one_page_per_sheet": "OnePagePerSheet",
        "tiff_binarization_method": "TiffBinarizationMethod",
    }

    @staticmethod
    def get_swagger_types():
        return ImageOrPrintOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return ImageOrPrintOptions.attribute_map

    def __init__(
        self,
        text_cross_type=None,
        gridline_type=None,
        output_blank_page_when_nothing_to_print=None,
        check_workbook_default_font=None,
        default_font=None,
        is_optimized=None,
        page_count=None,
        page_index=None,
        is_font_substitution_char_granularity=None,
        transparent=None,
        only_area=None,
        svg_fit_to_view_port=None,
        embeded_image_name_in_svg=None,
        all_columns_in_one_page_per_sheet=None,
        print_with_status_dialog=None,
        horizontal_resolution=None,
        vertical_resolution=None,
        default_edit_language=None,
        tiff_color_depth=None,
        tiff_compression=None,
        printing_page=None,
        quality=None,
        image_type=None,
        one_page_per_sheet=None,
        tiff_binarization_method=None,
        **kw
    ):
        """
        ImageOrPrintOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["text_cross_type"] = None
        self.container["gridline_type"] = None
        self.container["output_blank_page_when_nothing_to_print"] = None
        self.container["check_workbook_default_font"] = None
        self.container["default_font"] = None
        self.container["is_optimized"] = None
        self.container["page_count"] = None
        self.container["page_index"] = None
        self.container["is_font_substitution_char_granularity"] = None
        self.container["transparent"] = None
        self.container["only_area"] = None
        self.container["svg_fit_to_view_port"] = None
        self.container["embeded_image_name_in_svg"] = None
        self.container["all_columns_in_one_page_per_sheet"] = None
        self.container["print_with_status_dialog"] = None
        self.container["horizontal_resolution"] = None
        self.container["vertical_resolution"] = None
        self.container["default_edit_language"] = None
        self.container["tiff_color_depth"] = None
        self.container["tiff_compression"] = None
        self.container["printing_page"] = None
        self.container["quality"] = None
        self.container["image_type"] = None
        self.container["one_page_per_sheet"] = None
        self.container["tiff_binarization_method"] = None
        params = locals()
        self.text_cross_type = text_cross_type
        if "text_cross_type" in params:
            self.text_cross_type = params["text_cross_type"]

        self.gridline_type = gridline_type
        if "gridline_type" in params:
            self.gridline_type = params["gridline_type"]

        self.output_blank_page_when_nothing_to_print = (
            output_blank_page_when_nothing_to_print
        )
        if "output_blank_page_when_nothing_to_print" in params:
            self.output_blank_page_when_nothing_to_print = params[
                "output_blank_page_when_nothing_to_print"
            ]

        self.check_workbook_default_font = check_workbook_default_font
        if "check_workbook_default_font" in params:
            self.check_workbook_default_font = params["check_workbook_default_font"]

        self.default_font = default_font
        if "default_font" in params:
            self.default_font = params["default_font"]

        self.is_optimized = is_optimized
        if "is_optimized" in params:
            self.is_optimized = params["is_optimized"]

        self.page_count = page_count
        if "page_count" in params:
            self.page_count = params["page_count"]

        self.page_index = page_index
        if "page_index" in params:
            self.page_index = params["page_index"]

        self.is_font_substitution_char_granularity = (
            is_font_substitution_char_granularity
        )
        if "is_font_substitution_char_granularity" in params:
            self.is_font_substitution_char_granularity = params[
                "is_font_substitution_char_granularity"
            ]

        self.transparent = transparent
        if "transparent" in params:
            self.transparent = params["transparent"]

        self.only_area = only_area
        if "only_area" in params:
            self.only_area = params["only_area"]

        self.svg_fit_to_view_port = svg_fit_to_view_port
        if "svg_fit_to_view_port" in params:
            self.svg_fit_to_view_port = params["svg_fit_to_view_port"]

        self.embeded_image_name_in_svg = embeded_image_name_in_svg
        if "embeded_image_name_in_svg" in params:
            self.embeded_image_name_in_svg = params["embeded_image_name_in_svg"]

        self.all_columns_in_one_page_per_sheet = all_columns_in_one_page_per_sheet
        if "all_columns_in_one_page_per_sheet" in params:
            self.all_columns_in_one_page_per_sheet = params[
                "all_columns_in_one_page_per_sheet"
            ]

        self.print_with_status_dialog = print_with_status_dialog
        if "print_with_status_dialog" in params:
            self.print_with_status_dialog = params["print_with_status_dialog"]

        self.horizontal_resolution = horizontal_resolution
        if "horizontal_resolution" in params:
            self.horizontal_resolution = params["horizontal_resolution"]

        self.vertical_resolution = vertical_resolution
        if "vertical_resolution" in params:
            self.vertical_resolution = params["vertical_resolution"]

        self.default_edit_language = default_edit_language
        if "default_edit_language" in params:
            self.default_edit_language = params["default_edit_language"]

        self.tiff_color_depth = tiff_color_depth
        if "tiff_color_depth" in params:
            self.tiff_color_depth = params["tiff_color_depth"]

        self.tiff_compression = tiff_compression
        if "tiff_compression" in params:
            self.tiff_compression = params["tiff_compression"]

        self.printing_page = printing_page
        if "printing_page" in params:
            self.printing_page = params["printing_page"]

        self.quality = quality
        if "quality" in params:
            self.quality = params["quality"]

        self.image_type = image_type
        if "image_type" in params:
            self.image_type = params["image_type"]

        self.one_page_per_sheet = one_page_per_sheet
        if "one_page_per_sheet" in params:
            self.one_page_per_sheet = params["one_page_per_sheet"]

        self.tiff_binarization_method = tiff_binarization_method
        if "tiff_binarization_method" in params:
            self.tiff_binarization_method = params["tiff_binarization_method"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
