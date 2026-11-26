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

"""Options for reporting and AI analysis operations."""

from __future__ import annotations

from aspose.cells.cloud._internal.options import (
    Option,
    common_parameter,
    query_parameter,
    raw,
)

__all__ = [
    "Option",
    "color_position",
    "common_parameter",
    "new_column_name",
    "operation",
    "password",
    "query_parameter",
    "range_",
    "raw",
    "region",
    "sheet_name",
    "worksheet",
]


def worksheet(value: str) -> Option:
    """Restricts an analysis/calculation to a worksheet."""
    return common_parameter("worksheet", value)


def range_(value: str) -> Option:
    """Restricts an analysis/calculation to a cell range (A1 style)."""
    return common_parameter("range", value)


def operation(value: str) -> Option:
    """Sets the aggregation/calculation operation (e.g. ``count``, ``sum``)."""
    return common_parameter("operation", value)


def color_position(value: str) -> Option:
    """Sets the color position (e.g. ``fill`` or ``font``)."""
    return common_parameter("colorPosition", value)


def sheet_name(value: str) -> Option:
    """Scopes an AI analysis/calculation to a worksheet by name."""
    return common_parameter("sheetName", value)


def new_column_name(value: str) -> Option:
    """Names the category column produced by categorize."""
    return common_parameter("newColumnName", value)


def password(value: str) -> Option:
    """Sets the workbook open password."""
    return common_parameter("password", value)


def region(value: str) -> Option:
    """Sets the region."""
    return common_parameter("region", value)
