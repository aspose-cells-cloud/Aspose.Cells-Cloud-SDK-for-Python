# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="options.py">
#   Copyright (c) 2026 Aspose.Cells Cloud
# </copyright>
# <summary>
#   Permission is hereby granted, free of charge, to any person obtaining a copy
#  of this software and associated documentation files (the "Software"), to deal
#  in the Software without restriction, including without limitation the rights
#  to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
#  copies of the Software, and to permit persons to whom the Software is
#  furnished to do so, subject to the following conditions:
# 
#  The above copyright notice and this permission notice shall be included in all
#  copies or substantial portions of the Software.
# 
#  THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
#  IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
#  FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
#  AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
#  LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
#  OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
#  SOFTWARE.
# </summary>
# --------------------------------------------------------------------------------------------------------------------

"""Options for conversion and export operations."""

from __future__ import annotations

from typing import Any, Dict

from aspose.cells.cloud._internal.options import (
    Option,
    common_parameter,
    query_parameter,
    query_parameters,
    raw,
    save_options as _save_options,
)

__all__ = [
    "Option",
    "auto_columns_fit",
    "auto_rows_fit",
    "check_excel_restriction",
    "common_parameter",
    "fonts_location",
    "folder",
    "one_page_per_sheet",
    "out_path",
    "password",
    "query_parameter",
    "query_parameters",
    "raw",
    "region",
    "save_options",
    "storage_name",
]


def password(value: str) -> Option:
    """Sets the workbook open password."""
    return common_parameter("password", value)


def region(value: str) -> Option:
    """Sets the region."""
    return common_parameter("region", value)


def fonts_location(value: str) -> Option:
    """Sets the location of the fonts used for conversion."""
    return common_parameter("FontsLocation", value)


def out_path(value: str) -> Option:
    """Writes the output file to this cloud path instead of returning it."""
    return common_parameter("outPath", value)


def out_storage_name(value: str) -> Option:
    """Sets the cloud storage name for the output file."""
    return common_parameter("outStorageName", value)


def storage_name(value: str) -> Option:
    """Sets the cloud storage name that contains the workbook."""
    return common_parameter("storageName", value)


def folder(value: str) -> Option:
    """Sets the cloud folder that contains the workbook."""
    return common_parameter("folder", value)


def auto_rows_fit(value: bool) -> Option:
    """Fits rows automatically before conversion."""
    return common_parameter("AutoRowsFit", value)


def auto_columns_fit(value: bool) -> Option:
    """Fits columns automatically before conversion."""
    return common_parameter("AutoColumnsFit", value)


def check_excel_restriction(value: bool) -> Option:
    """Checks the Excel restriction before conversion."""
    return common_parameter("checkExcelRestriction", value)


def one_page_per_sheet(value: bool) -> Option:
    """Fits each worksheet onto one page for PDF output."""
    return common_parameter("onePagePerSheet", value)


def save_options(value: Any) -> Option:
    """Attaches a SaveOptions model or mapping to the request."""
    return _save_options(value)
