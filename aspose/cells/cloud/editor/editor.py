# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="editor.py">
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

"""Worksheet-management helpers for local spreadsheets (v4.0 API)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable, List, Optional

from aspose.cells.cloud._internal.options import (
    Option,
    apply_options,
    common_parameter,
)
from aspose.cells.cloud._internal.requests import load_request_class
from aspose.cells.cloud._internal.sdkutil import (
    do_checked,
    read_source,
    require,
    response_bytes,
    response_json,
    write_sink,
)


@dataclass(frozen=True)
class Worksheet:
    """One worksheet returned by :func:`list_worksheets`."""

    name: str
    type: str = ""


def add_worksheet(client: Any, src: Any, sink: Any, sheet_name: str,
                  options: Optional[Iterable[Option]] = None) -> None:
    """Adds a worksheet and writes the updated workbook to ``sink``.

    Position the sheet with :func:`position`.
    """
    require(sheet_name, "sheet name is required")
    data = read_source(src)
    request_class = load_request_class("AddWorksheetToSpreadsheet")
    request = request_class(spreadsheet=data)
    apply_options(request, [common_parameter("sheetName", sheet_name)])
    apply_options(request, options)

    response = do_checked(client, request)
    write_sink(sink, response_bytes(response))


def delete_worksheet(client: Any, src: Any, sink: Any, sheet_name: str,
                     options: Optional[Iterable[Option]] = None) -> None:
    """Deletes a worksheet and writes the updated workbook to ``sink``."""
    require(sheet_name, "sheet name is required")
    data = read_source(src)
    request_class = load_request_class("DeleteWorksheetFromSpreadsheet")
    request = request_class(sheet_name=sheet_name, spreadsheet=data)
    apply_options(request, options)

    response = do_checked(client, request)
    write_sink(sink, response_bytes(response))


def rename_worksheet(client: Any, src: Any, sink: Any, old_name: str,
                     new_name: str,
                     options: Optional[Iterable[Option]] = None) -> None:
    """Renames a worksheet and writes the updated workbook to ``sink``."""
    require(old_name and new_name, "old and new sheet names are required")
    data = read_source(src)
    request_class = load_request_class("RenameWorksheetInSpreadsheet")
    request = request_class(
        source_name=old_name, spreadsheet=data, target_name=new_name)
    apply_options(request, options)

    response = do_checked(client, request)
    write_sink(sink, response_bytes(response))


def move_worksheet(client: Any, src: Any, sink: Any, worksheet: str,
                   position: int,
                   options: Optional[Iterable[Option]] = None) -> None:
    """Moves a worksheet to a zero-based position in the updated workbook."""
    require(worksheet, "worksheet name is required")
    data = read_source(src)
    request_class = load_request_class("MoveWorksheetInSpreadsheet")
    request = request_class(
        position=position, spreadsheet=data, worksheet=worksheet)
    apply_options(request, options)

    response = do_checked(client, request)
    write_sink(sink, response_bytes(response))


def list_worksheets(client: Any, src: Any,
                    options: Optional[Iterable[Option]] = None) -> List[Worksheet]:
    """Returns the worksheets of a local spreadsheet."""
    data = read_source(src)
    request_class = load_request_class("GetWorksheetsWithLocalSpreadsheet")
    request = request_class(spreadsheet=data)
    apply_options(request, options)

    response = do_checked(client, request)
    payload = response_json(response) or []
    return [
        Worksheet(
            name=item.get("WorksheetName", ""),
            type=item.get("SheetType", ""),
        )
        for item in payload
    ]


def create_spreadsheet(client: Any, sink: Any,
                       options: Optional[Iterable[Option]] = None) -> None:
    """Creates a new workbook and writes it to ``sink``.

    Initialize it from a cloud template with :func:`template`.
    """
    request_class = load_request_class("CreateSpreadsheet")
    request = request_class()
    apply_options(request, options)

    response = do_checked(client, request)
    write_sink(sink, response_bytes(response))


__all__ = [
    "Worksheet",
    "add_worksheet",
    "create_spreadsheet",
    "delete_worksheet",
    "list_worksheets",
    "move_worksheet",
    "rename_worksheet",
]
