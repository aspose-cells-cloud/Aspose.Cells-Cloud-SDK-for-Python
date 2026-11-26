# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="split.py">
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

"""Split helpers for local and cloud spreadsheets."""

from __future__ import annotations

from typing import Any, Iterable, Optional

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
    split_workbook_ref,
    workbook_params,
    write_sink,
)


def split_spreadsheet(client: Any, src: Any, sink: Any,
                      options: Optional[Iterable[Option]] = None) -> None:
    """Splits a local spreadsheet by worksheets.

    Set the target format with :func:`out_format`; optionally scope the split
    with :func:`from_` and :func:`to`.
    """
    data = read_source(src)
    request_class = load_request_class("SplitSpreadsheet")
    request = request_class(spreadsheet=data)
    apply_options(request, options)

    response = do_checked(client, request)
    write_sink(sink, response_bytes(response))


def split_remote_spreadsheet(client: Any, ref: Any, out_path: str,
                             options: Optional[Iterable[Option]] = None):
    """Splits a cloud spreadsheet into files written under ``out_path``.

    Returns the raw response so the caller can inspect the resulting file list.
    """
    name, folder, storage_name = split_workbook_ref(ref)
    require(name, "workbook name is required")
    require(out_path, "out_path is required")

    request_class = load_request_class("SplitRemoteSpreadsheet")
    request = request_class(name=name)
    apply_options(request, workbook_params(folder, storage_name))
    apply_options(request, [common_parameter("outPath", out_path)])
    apply_options(request, options)

    return do_checked(client, request)


__all__ = ["split_remote_spreadsheet", "split_spreadsheet"]
