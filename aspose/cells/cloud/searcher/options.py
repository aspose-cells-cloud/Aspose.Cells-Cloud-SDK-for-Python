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

"""Options for search and replace operations."""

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
    "cell_area",
    "common_parameter",
    "folder",
    "ignoring_case",
    "password",
    "query_parameter",
    "query_parameters",
    "raw",
    "region",
    "storage_name",
    "worksheet",
]


def worksheet(value: str) -> Option:
    """Scopes the search or replace to one worksheet."""
    return common_parameter("worksheet", value)


def cell_area(value: str) -> Option:
    """Scopes the search or replace to a cell range (A1 style)."""
    return common_parameter("cellArea", value)


def ignoring_case(value: bool) -> Option:
    """Requests a case-insensitive search."""
    return common_parameter("ignoringCase", value)


def password(value: str) -> Option:
    """Sets the workbook open password."""
    return common_parameter("password", value)


def region(value: str) -> Option:
    """Sets the region."""
    return common_parameter("region", value)


def folder(value: str) -> Option:
    """Sets the cloud folder that contains the workbook."""
    return common_parameter("folder", value)


def storage_name(value: str) -> Option:
    """Sets the cloud storage name."""
    return common_parameter("storageName", value)
