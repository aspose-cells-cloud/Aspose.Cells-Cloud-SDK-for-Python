# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="search.py">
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

"""Find-and-replace helpers for local and cloud spreadsheets (v4.0 API)."""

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
    split_workbook_ref,
    workbook_params,
    write_sink,
)


@dataclass(frozen=True)
class TextItem:
    """A single text match returned by the search endpoints."""

    text: str
    worksheet: str = ""
    position: str = ""


def _decode_text_items(response: Any) -> List[TextItem]:
    payload = response_json(response) or {}
    items = payload.get("TextItems") or []
    return [
        TextItem(
            text=item.get("Content", ""),
            worksheet=item.get("Worksheet", ""),
            position=item.get("Position", ""),
        )
        for item in items
    ]


def search(client: Any, src: Any, worksheet: str, text: str,
           options: Optional[Iterable[Option]] = None) -> List[TextItem]:
    """Searches a local spreadsheet for ``text`` within ``worksheet``."""
    require(worksheet, "worksheet is required")
    require(text, "text is required")
    data = read_source(src)

    request_class = load_request_class("SearchSpreadsheetContent")
    request = request_class(search_text=text, spreadsheet=data)
    apply_options(request, [common_parameter("worksheet", worksheet)])
    apply_options(request, options)

    response = do_checked(client, request)
    return _decode_text_items(response)


def replace(client: Any, src: Any, sink: Any, old_value: str, new_value: str,
            options: Optional[Iterable[Option]] = None) -> None:
    """Replaces text in a local spreadsheet and writes the result to ``sink``."""
    data = read_source(src)
    request_class = load_request_class("ReplaceSpreadsheetContent")
    request = request_class(
        replace_text=new_value, search_text=old_value, spreadsheet=data)
    apply_options(request, options)

    response = do_checked(client, request)
    write_sink(sink, response_bytes(response))


def search_worksheet(client: Any, ref: Any, worksheet: str, text: str,
                     options: Optional[Iterable[Option]] = None) -> List[TextItem]:
    """Searches text in a worksheet of a cloud workbook."""
    name, folder, storage_name = split_workbook_ref(ref)
    require(name and worksheet and text,
            "workbook name, worksheet and text are required")

    request_class = load_request_class("SearchContentInRemoteWorksheet")
    request = request_class(name=name, search_text=text, worksheet=worksheet)
    apply_options(request, workbook_params(folder, storage_name))
    apply_options(request, options)

    response = do_checked(client, request)
    return _decode_text_items(response)


def search_range(client: Any, ref: Any, worksheet: str, cell_area: str,
                 text: str,
                 options: Optional[Iterable[Option]] = None) -> List[TextItem]:
    """Searches text in a cell range of a cloud worksheet."""
    name, folder, storage_name = split_workbook_ref(ref)
    require(name and worksheet and cell_area and text,
            "workbook name, worksheet, cell area and text are required")

    request_class = load_request_class("SearchContentInRemoteRange")
    request = request_class(
        cell_area=cell_area, name=name, search_text=text, worksheet=worksheet)
    apply_options(request, workbook_params(folder, storage_name))
    apply_options(request, options)

    response = do_checked(client, request)
    return _decode_text_items(response)


def replace_workbook(client: Any, ref: Any, old_value: str, new_value: str,
                     options: Optional[Iterable[Option]] = None) -> None:
    """Replaces text in a cloud workbook in place."""
    name, folder, storage_name = split_workbook_ref(ref)
    require(name and old_value and new_value,
            "workbook name, old value and new value are required")

    request_class = load_request_class("ReplaceContentInRemoteSpreadsheet")
    request = request_class(name=name, replace_text=new_value, search_text=old_value)
    apply_options(request, workbook_params(folder, storage_name))
    apply_options(request, options)
    do_checked(client, request)


def replace_worksheet(client: Any, ref: Any, worksheet: str, old_value: str,
                      new_value: str,
                      options: Optional[Iterable[Option]] = None) -> None:
    """Replaces text in a worksheet of a cloud workbook in place."""
    name, folder, storage_name = split_workbook_ref(ref)
    require(name and worksheet and old_value and new_value,
            "workbook name, worksheet, old value and new value are required")

    request_class = load_request_class("ReplaceContentInRemoteWorksheet")
    request = request_class(
        name=name, replace_text=new_value, search_text=old_value,
        worksheet=worksheet)
    apply_options(request, workbook_params(folder, storage_name))
    apply_options(request, options)
    do_checked(client, request)


def replace_range(client: Any, ref: Any, worksheet: str, cell_area: str,
                  old_value: str, new_value: str,
                  options: Optional[Iterable[Option]] = None) -> None:
    """Replaces text in a cell range of a cloud worksheet in place."""
    name, folder, storage_name = split_workbook_ref(ref)
    require(name and worksheet and cell_area and old_value and new_value,
            "workbook name, worksheet, cell area, old value and new value "
            "are required")

    request_class = load_request_class("ReplaceContentInRemoteRange")
    request = request_class(
        cell_area=cell_area, name=name, replace_text=new_value,
        search_text=old_value, worksheet=worksheet)
    apply_options(request, workbook_params(folder, storage_name))
    apply_options(request, options)
    do_checked(client, request)


__all__ = [
    "TextItem",
    "replace",
    "replace_range",
    "replace_workbook",
    "replace_worksheet",
    "search",
    "search_range",
    "search_worksheet",
]
