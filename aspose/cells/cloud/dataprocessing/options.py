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

"""Options for import, merge and split operations."""

from __future__ import annotations

from aspose.cells.cloud._internal.options import (
    Option,
    common_parameter,
    query_parameter,
    query_parameters,
    raw,
)

__all__ = [
    "Option",
    "common_parameter",
    "convert_numeric_data",
    "fonts_location",
    "from_",
    "insert",
    "merge_in_one_sheet",
    "out_format",
    "out_path",
    "out_storage_name",
    "password",
    "query_parameter",
    "query_parameters",
    "raw",
    "region",
    "splitter",
    "to",
]


def insert(value: bool) -> Option:
    """Inserts data instead of overwriting the target cells."""
    return common_parameter("insert", value)


def convert_numeric_data(value: bool) -> Option:
    """Converts imported numeric strings to numeric cell values."""
    return common_parameter("convertNumericData", value)


def splitter(value: str) -> Option:
    """Sets the column delimiter for CSV imports (default ``","``)."""
    return common_parameter("splitter", value)


def out_format(value: str) -> Option:
    """Sets the target format of merged or split output."""
    return common_parameter("outFormat", value)


def merge_in_one_sheet(value: bool) -> Option:
    """Merges all worksheets into a single sheet."""
    return common_parameter("mergeInOneSheet", value)


def from_(value: int) -> Option:
    """Starts a split at the given zero-based worksheet index."""
    return common_parameter("from", value)


def to(value: int) -> Option:
    """Ends a split at the given zero-based worksheet index."""
    return common_parameter("to", value)


def fonts_location(value: str) -> Option:
    """Sets the fonts location used for merge/split output."""
    return common_parameter("fontsLocation", value)


def out_path(value: str) -> Option:
    """Writes the output to this cloud path instead of returning it."""
    return common_parameter("outPath", value)


def out_storage_name(value: str) -> Option:
    """Sets the cloud storage name for the output file."""
    return common_parameter("outStorageName", value)


def password(value: str) -> Option:
    """Sets the workbook open password."""
    return common_parameter("password", value)


def region(value: str) -> Option:
    """Sets the region."""
    return common_parameter("region", value)
