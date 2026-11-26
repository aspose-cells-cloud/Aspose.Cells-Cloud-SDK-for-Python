# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="conversion.py">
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

"""High-level spreadsheet conversion and export helpers (v4.0 API)."""

from __future__ import annotations

from typing import Any, Iterable, Optional

from aspose.cells.cloud._internal.options import Option, apply_options
from aspose.cells.cloud._internal.requests import load_request_class
from aspose.cells.cloud._internal.sdkutil import (
    do_checked,
    read_source,
    require,
    response_bytes,
    split_workbook_ref,
    workbook_params,
    write_sink,
)
from aspose.cells.cloud.converter.formats import (
    FORMAT_CSV,
    FORMAT_DOCX,
    FORMAT_HTML,
    FORMAT_JSON,
    FORMAT_PDF,
    FORMAT_PNG,
    FORMAT_SQL,
    FORMAT_XLSX,
)


def convert(client: Any, src: Any, sink: Any, format: str,
            options: Optional[Iterable[Option]] = None) -> None:
    """Converts a local spreadsheet to ``format`` and writes the result to ``sink``.

    Uses ``PUT /v4.0/cells/convert/spreadsheet``.
    """
    require(format, "format is required")
    data = read_source(src)
    request_class = load_request_class("ConvertSpreadsheet")
    request = request_class(format=format, spreadsheet=data)
    apply_options(request, options)

    response = do_checked(client, request)
    write_sink(sink, response_bytes(response))


def convert_to_pdf(client: Any, src: Any, sink: Any,
                   options: Optional[Iterable[Option]] = None) -> None:
    """Converts a spreadsheet to PDF."""
    convert(client, src, sink, FORMAT_PDF, options)


def convert_to_csv(client: Any, src: Any, sink: Any,
                   options: Optional[Iterable[Option]] = None) -> None:
    """Converts a spreadsheet to CSV."""
    convert(client, src, sink, FORMAT_CSV, options)


def convert_to_json(client: Any, src: Any, sink: Any,
                    options: Optional[Iterable[Option]] = None) -> None:
    """Converts a spreadsheet to JSON."""
    convert(client, src, sink, FORMAT_JSON, options)


def convert_to_html(client: Any, src: Any, sink: Any,
                    options: Optional[Iterable[Option]] = None) -> None:
    """Converts a spreadsheet to HTML."""
    convert(client, src, sink, FORMAT_HTML, options)


def convert_to_xlsx(client: Any, src: Any, sink: Any,
                    options: Optional[Iterable[Option]] = None) -> None:
    """Converts a spreadsheet to XLSX."""
    convert(client, src, sink, FORMAT_XLSX, options)


def convert_to_png(client: Any, src: Any, sink: Any,
                   options: Optional[Iterable[Option]] = None) -> None:
    """Converts a spreadsheet to PNG."""
    convert(client, src, sink, FORMAT_PNG, options)


def convert_to_docx(client: Any, src: Any, sink: Any,
                    options: Optional[Iterable[Option]] = None) -> None:
    """Converts a spreadsheet to DOCX."""
    convert(client, src, sink, FORMAT_DOCX, options)


def convert_to_sql(client: Any, src: Any, sink: Any,
                   options: Optional[Iterable[Option]] = None) -> None:
    """Converts a spreadsheet to SQL."""
    convert(client, src, sink, FORMAT_SQL, options)


def workbook(client: Any, ref: Any, sink: Any, format: str,
             options: Optional[Iterable[Option]] = None) -> None:
    """Exports a cloud workbook to ``format`` and writes the result to ``sink``.

    ``ref`` is a :class:`~aspose.cells.cloud.workbook_ref.WorkbookRef` or a
    cloud file name. Uses ``PUT /v4.0/cells/{name}/export``.
    """
    name, folder, storage_name = split_workbook_ref(ref)
    require(name, "workbook name is required")
    require(format, "format is required")

    request_class = load_request_class("ExportSpreadsheetAsFormat")
    request = request_class(format=format, name=name)
    apply_options(request, workbook_params(folder, storage_name))
    apply_options(request, options)

    response = do_checked(client, request)
    write_sink(sink, response_bytes(response))


def worksheet(client: Any, ref: Any, worksheet_name: str, sink: Any,
              format: str,
              options: Optional[Iterable[Option]] = None) -> None:
    """Exports one worksheet of a cloud workbook to ``format``.

    Uses ``PUT /v4.0/cells/{name}/worksheets/{worksheet}/export``.
    """
    name, folder, storage_name = split_workbook_ref(ref)
    require(name, "workbook name is required")
    require(worksheet_name, "worksheet name is required")
    require(format, "format is required")

    request_class = load_request_class("ExportWorksheetAsFormat")
    request = request_class(format=format, name=name, worksheet=worksheet_name)
    apply_options(request, workbook_params(folder, storage_name))
    apply_options(request, options)

    response = do_checked(client, request)
    write_sink(sink, response_bytes(response))


#: Aliases matching the operation names used in the Go facade.
workbook_export = workbook
worksheet_export = worksheet

__all__ = [
    "convert",
    "convert_to_csv",
    "convert_to_docx",
    "convert_to_html",
    "convert_to_json",
    "convert_to_pdf",
    "convert_to_png",
    "convert_to_sql",
    "convert_to_xlsx",
    "workbook",
    "workbook_export",
    "worksheet",
    "worksheet_export",
]
