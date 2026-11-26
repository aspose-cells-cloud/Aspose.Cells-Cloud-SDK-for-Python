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

"""Options for data-cleansing operations."""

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
    "out_path",
    "out_storage_name",
    "password",
    "query_parameter",
    "query_parameters",
    "range_",
    "raw",
    "region",
    "table",
    "worksheet",
]


def worksheet(value: str) -> Option:
    """Scopes duplicate removal to one worksheet."""
    return common_parameter("worksheet", value)


def range_(value: str) -> Option:
    """Scopes duplicate removal to one cell range (A1 style, e.g. ``A1:D20``)."""
    return common_parameter("range", value)


def table(value: str) -> Option:
    """Scopes duplicate removal to a named table."""
    return common_parameter("table", value)


def out_path(value: str) -> Option:
    """Writes the cleaned workbook to this cloud path."""
    return common_parameter("outPath", value)


def out_storage_name(value: str) -> Option:
    """Sets the cloud storage name for the output workbook."""
    return common_parameter("outStorageName", value)


def password(value: str) -> Option:
    """Sets the workbook open password."""
    return common_parameter("password", value)


def region(value: str) -> Option:
    """Sets the region."""
    return common_parameter("region", value)
