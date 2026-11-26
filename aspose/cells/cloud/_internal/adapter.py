# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="adapter.py">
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

"""Adapts swagger-style generated requests to ``CellsCloudClient.do()``."""

from __future__ import annotations

from typing import Any, Dict, Optional

from aspose.cells.cloud._internal.serializer import Serializer
from aspose.cells.cloud.request_option import RequestOption


class RequestAdapter(RequestOption):
    """Exposes ``create_http_request()`` through the ``RequestOption`` API.

    Generated request classes describe themselves as a plain dictionary. The
    SDK client consumes :class:`~aspose.cells.cloud.request_option.RequestOption`
    objects, so facade code wraps every generated request in this adapter.
    """

    def __init__(self, request: Any) -> None:
        self._serializer = Serializer()
        self._http = request.create_http_request(self._serializer)

    def get_method(self) -> str:
        return self._http["method"]

    def get_path(self) -> str:
        path = self._http["path"]
        return "/" + path.lstrip("/")

    def get_query_parameters(self) -> Dict[str, Any]:
        return dict(self._http.get("query_params") or [])

    def get_header_parameters(self) -> Dict[str, str]:
        return dict(self._http.get("header_params") or {})

    def get_json_body(self) -> Optional[Any]:
        body = self._http.get("body")
        if body is None:
            return None
        return self._serializer.sanitize_for_serialization(body)

    def get_multipart_form(self) -> Optional[Dict[str, Any]]:
        form: Dict[str, Any] = {}
        for name, value in self._http.get("form_params") or []:
            form[name] = self._serializer.sanitize_for_serialization(value)
        for name, value in (self._http.get("files") or {}).items():
            form[name] = value
        return form or None
