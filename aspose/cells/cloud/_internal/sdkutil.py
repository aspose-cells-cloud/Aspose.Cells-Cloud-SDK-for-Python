# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="sdkutil.py">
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

"""Shared execution, I/O and validation helpers for the facade packages."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable, List, Tuple

from aspose.cells.cloud._internal.adapter import RequestAdapter
from aspose.cells.cloud._internal.options import Option, apply_options, common_parameter
from aspose.cells.cloud.sdk_error import ApiException
from aspose.cells.cloud.workbook_ref import WorkbookRef


def require(condition: Any, message: str) -> None:
    """Raises ``ValueError`` when ``condition`` is false."""
    if not condition:
        raise ValueError(message)


def do_checked(client: Any, request: Any):
    """Executes a generated request, raising ``ApiException`` on non-2xx."""
    if client is None:
        raise ValueError("client is required")
    response = client.do(RequestAdapter(request))
    is_success = getattr(response, "is_success", None)
    if callable(is_success) and not is_success():
        text = getattr(response, "text", None)
        body = text() if callable(text) else None
        raise ApiException(getattr(response, "status_code", 0), body)
    return response


def response_bytes(response: Any) -> bytes:
    """Returns a response body as bytes."""
    to_bytes = getattr(response, "to_bytes", None)
    if callable(to_bytes):
        return to_bytes()
    body = getattr(response, "body", b"")
    return body if isinstance(body, bytes) else str(body).encode("utf-8")


def response_json(response: Any) -> Any:
    """Decodes a response body as JSON."""
    get_json = getattr(response, "get_json", None)
    if callable(get_json):
        return get_json()
    body = getattr(response, "body", b"")
    if isinstance(body, bytes):
        body = body.decode("utf-8", errors="replace")
    return json.loads(body)


def read_source(source: Any) -> bytes:
    """Normalizes a DataSource / path / bytes / file-like value to bytes."""
    if source is None:
        raise ValueError("data source is required")
    if isinstance(source, (bytes, bytearray, memoryview)):
        return bytes(source)
    if isinstance(source, (str, Path)):
        with open(source, "rb") as stream:
            return stream.read()
    read = getattr(source, "read", None)
    if callable(read):
        data = read()
        if isinstance(data, str):
            return data.encode("utf-8")
        return bytes(data)
    raise TypeError("unsupported data source: %r" % (type(source).__name__,))


def write_sink(sink: Any, data: bytes) -> None:
    """Writes bytes to a DataSink / path / writable file-like value."""
    if sink is None:
        raise ValueError("data sink is required")
    if isinstance(sink, (str, Path)):
        with open(sink, "wb") as stream:
            stream.write(data)
        return
    write = getattr(sink, "write", None)
    if callable(write):
        write(data)
        return
    raise TypeError("unsupported data sink: %r" % (type(sink).__name__,))


def split_workbook_ref(ref: Any) -> Tuple[str, str, str]:
    """Normalizes a WorkbookRef / name string to (name, folder, storage)."""
    if isinstance(ref, WorkbookRef):
        return ref.name, ref.folder, ref.storage_name
    if isinstance(ref, str):
        return ref, "", ""
    raise ValueError("workbook must be a WorkbookRef or a file name")


def workbook_params(folder: str, storage_name: str) -> List[Option]:
    """Expands a workbook location into request options."""
    options: List[Option] = []
    if folder:
        options.append(common_parameter("folder", folder))
    if storage_name:
        options.append(common_parameter("storageName", storage_name))
    return options


def apply_all(request: Any, options: Iterable[Option]) -> None:
    """Applies an iterable of options (convenience wrapper)."""
    apply_options(request, options)
