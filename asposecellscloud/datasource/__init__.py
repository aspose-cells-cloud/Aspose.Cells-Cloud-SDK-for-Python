# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="__init__.py">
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

"""Data sources and sinks used by the convenience facade packages."""

from __future__ import annotations

import io
import urllib.request
from pathlib import Path
from typing import Any, Optional


class DataSource:
    """A readable source of spreadsheet bytes."""

    def read(self) -> bytes:  # pragma: no cover - interface
        raise NotImplementedError


class DataSink:
    """A writable destination for spreadsheet bytes."""

    def write(self, data: bytes) -> None:  # pragma: no cover - interface
        raise NotImplementedError


class FilePathSource(DataSource):
    """Reads a spreadsheet from a local file path."""

    def __init__(self, path: Any) -> None:
        self.path = Path(path)

    def read(self) -> bytes:
        with open(self.path, "rb") as stream:
            return stream.read()


class BytesSource(DataSource):
    """Reads a spreadsheet from an in-memory byte string."""

    def __init__(self, data: bytes) -> None:
        self.data = bytes(data)

    def read(self) -> bytes:
        return self.data


class ReaderSource(DataSource):
    """Reads a spreadsheet from a caller-owned readable stream.

    The stream stays open after :meth:`read` (the caller owns it).
    """

    def __init__(self, reader: Any) -> None:
        self.reader = reader

    def read(self) -> bytes:
        data = self.reader.read()
        return data if isinstance(data, bytes) else str(data).encode("utf-8")


class FilePathSink(DataSink):
    """Writes the result to a local file path."""

    def __init__(self, path: Any) -> None:
        self.path = Path(path)

    def write(self, data: bytes) -> None:
        with open(self.path, "wb") as stream:
            stream.write(data)


class BytesSink(DataSink):
    """Collects the result in memory."""

    def __init__(self) -> None:
        self._buffer = io.BytesIO()

    def write(self, data: bytes) -> None:
        self._buffer.write(data)

    @property
    def value(self) -> bytes:
        """Returns the collected bytes."""
        return self._buffer.getvalue()

    def to_bytes(self) -> bytes:
        """Returns the collected bytes."""
        return self._buffer.getvalue()


class UrlPathSink(DataSink):
    """Uploads the result with an HTTP PUT to a URL.

    Useful for pre-signed cloud-storage URLs. A non-2xx response raises the
    underlying :class:`urllib.error.HTTPError`.
    """

    def __init__(self, url: str, content_type: str = "application/octet-stream",
                 timeout: Optional[int] = None) -> None:
        self.url = url
        self.content_type = content_type
        self.timeout = timeout

    def write(self, data: bytes) -> None:
        request = urllib.request.Request(
            self.url, data=data, method="PUT",
            headers={"Content-Type": self.content_type},
        )
        with urllib.request.urlopen(request, timeout=self.timeout):
            pass


__all__ = [
    "BytesSink",
    "BytesSource",
    "DataSink",
    "DataSource",
    "FilePathSink",
    "FilePathSource",
    "ReaderSource",
    "UrlPathSink",
]
