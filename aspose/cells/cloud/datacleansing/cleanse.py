# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="cleanse.py">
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

"""High-level spreadsheet cleansing helpers."""

from __future__ import annotations

from typing import Any, Iterable, Optional

from aspose.cells.cloud._internal.options import Option, apply_options
from aspose.cells.cloud._internal.requests import load_request_class
from aspose.cells.cloud._internal.sdkutil import (
    do_checked,
    read_source,
    response_bytes,
    write_sink,
)


def _clean(client: Any, src: Any, sink: Any, operation: str,
           options: Optional[Iterable[Option]]) -> None:
    data = read_source(src)
    request_class = load_request_class(operation)
    request = request_class(spreadsheet=data)
    apply_options(request, options)

    response = do_checked(client, request)
    write_sink(sink, response_bytes(response))


def remove_blank_rows(client: Any, src: Any, sink: Any,
                      options: Optional[Iterable[Option]] = None) -> None:
    """Removes blank rows and writes the cleaned workbook to ``sink``."""
    _clean(client, src, sink, "RemoveSpreadsheetBlankRows", options)


def remove_blank_columns(client: Any, src: Any, sink: Any,
                         options: Optional[Iterable[Option]] = None) -> None:
    """Removes blank columns and writes the cleaned workbook to ``sink``."""
    _clean(client, src, sink, "RemoveSpreadsheetBlankColumns", options)


def remove_blank_worksheets(client: Any, src: Any, sink: Any,
                            options: Optional[Iterable[Option]] = None) -> None:
    """Removes blank worksheets and writes the cleaned workbook to ``sink``."""
    _clean(client, src, sink, "RemoveSpreadsheetBlankWorksheets", options)


def remove_duplicates(client: Any, src: Any, sink: Any,
                      options: Optional[Iterable[Option]] = None) -> None:
    """Removes duplicate rows and writes the cleaned workbook to ``sink``."""
    _clean(client, src, sink, "RemoveDuplicates", options)


__all__ = [
    "remove_blank_columns",
    "remove_blank_rows",
    "remove_blank_worksheets",
    "remove_duplicates",
]
