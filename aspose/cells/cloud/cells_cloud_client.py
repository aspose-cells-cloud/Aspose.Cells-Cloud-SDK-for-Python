# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="cells_cloud_client.py">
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

"""The Aspose.Cells Cloud SDK client."""

from __future__ import annotations

import json
import os
import threading
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import requests

from aspose.cells.cloud.configuration import Configuration
from aspose.cells.cloud.request_option import RequestOption
from aspose.cells.cloud.rich_response import RichResponse
from aspose.cells.cloud.sdk_error import ApiException, SDKError
from aspose.cells.cloud.version import USER_AGENT, __version__


class CellsCloudClient:
    """Client for the Aspose.Cells Cloud REST API.

    Authenticates using OAuth2 client-credentials and executes
    :class:`RequestOption` instances against the configured base URL.

    Args:
        client_id: Aspose Cloud Client ID.
        client_secret: Aspose Cloud Client Secret.
        base_url: Base URL (defaults to ``https://api.aspose.cloud``).
        auth_url: OAuth2 token endpoint. Defaults to the versioned production
            endpoint ``{base_url}/v{api_version}/cells/connect/token``.
        api_version: API version used for authentication (``"4.0"`` or
            ``"3.0"``); the token is acquired from the matching
            ``/v{api_version}/cells/connect/token`` endpoint.
        timeout: Request timeout in seconds.
        retries: Number of automatic retries on transient failures.
        raise_on_error: When ``True``, ``do()`` raises
            :class:`~aspose.cells.cloud.sdk_error.ApiException` for non-2xx
            responses instead of returning them.
    """

    def __init__(
        self,
        client_id: str,
        client_secret: str,
        base_url: str = "https://api.aspose.cloud",
        auth_url: Optional[str] = None,
        api_version: str = "4.0",
        timeout: int = 300,
        retries: int = 0,
        raise_on_error: bool = False,
    ) -> None:
        if not client_id:
            raise ValueError("client_id is required")
        if not client_secret:
            raise ValueError("client_secret is required")

        self.configuration = Configuration(
            client_id=client_id,
            client_secret=client_secret,
            base_url=base_url,
            auth_url=auth_url,
            api_version=api_version,
            timeout=timeout,
            retries=retries,
            raise_on_error=raise_on_error,
        )

        self._session = requests.Session()
        self._token_lock = threading.Lock()
        self._access_token: Optional[str] = None
        self._token_expires_at: float = 0.0

    # ------------------------------------------------------------------ #
    # Configuration
    # ------------------------------------------------------------------ #
    def get_configuration(self) -> Configuration:
        """Returns the underlying :class:`Configuration`."""
        return self.configuration

    # ------------------------------------------------------------------ #
    # Authentication
    # ------------------------------------------------------------------ #
    def get_access_token(self) -> str:
        """Returns a valid OAuth2 access token (cached until near expiry).

        The token is acquired from the versioned token endpoint
        ``{base_url}/v{api_version}/cells/connect/token`` (see
        :meth:`aspose.cells.cloud.configuration.Configuration.get_auth_url`).
        """
        return self._request_oauth_token()

    def _request_oauth_token(self) -> str:
        """Acquires (and caches) an OAuth2 access token via client credentials."""
        with self._token_lock:
            if self._access_token and time.time() < self._token_expires_at - 60:
                return self._access_token

            payload = {
                "grant_type": "client_credentials",
                "client_id": self.configuration.client_id,
                "client_secret": self.configuration.client_secret,
            }
            response = self._session.post(
                self.configuration.auth_url,
                data=payload,
                timeout=self.configuration.timeout,
            )
            if response.status_code >= 400:
                raise SDKError(
                    "Failed to acquire OAuth2 access token: %s" % response.text[:512],
                    status_code=response.status_code,
                    body=response.text,
                )

            token_data = response.json()
            self._access_token = token_data.get("access_token")
            if not self._access_token:
                raise SDKError("OAuth2 token response did not contain an access token.")

            expires_in = int(token_data.get("expires_in", 3600))
            self._token_expires_at = time.time() + expires_in
            return self._access_token

    # ------------------------------------------------------------------ #
    # Request execution
    # ------------------------------------------------------------------ #
    def _authorization_headers(self) -> Dict[str, str]:
        token = self._request_oauth_token()
        return {
            "Authorization": "Bearer %s" % token,
            "x-aspose-client": USER_AGENT,
            "x-aspose-client-version": __version__,
            "Accept": "application/json",
        }

    def _invalidate_token(self) -> None:
        """Forces the next call to re-acquire an OAuth2 access token."""
        with self._token_lock:
            self._access_token = None
            self._token_expires_at = 0.0

    @staticmethod
    def _to_query_string(params: Optional[Dict[str, Any]]) -> Optional[Dict[str, str]]:
        """Normalises query parameter values to strings."""
        if not params:
            return None
        result: Dict[str, str] = {}
        for key, value in params.items():
            if value is None:
                continue
            if isinstance(value, bool):
                result[key] = "true" if value else "false"
            else:
                result[key] = str(value)
        return result or None

    @staticmethod
    def _is_file_value(value: Any) -> bool:
        """Returns ``True`` when a form value denotes a file part.

        A form value is treated as a file when it is:
          * an existing local file path (``str`` or :class:`pathlib.Path`),
          * raw binary content (``bytes`` / ``bytearray`` / ``memoryview``),
          * a file-like object exposing ``.read()``,
          * a ``requests``-style ``(filename, content[, content_type])`` tuple.

        Anything else is sent as a plain multipart form field.
        """
        if isinstance(value, (bytes, bytearray, memoryview)):
            return True
        if hasattr(value, "read"):
            return True
        if isinstance(value, (str, Path)):
            return os.path.isfile(value)
        if isinstance(value, tuple) and len(value) in (2, 3, 4):
            return True
        return False

    @staticmethod
    def _file_part(
        field_name: str,
        value: Any,
        opened: Optional[List[Any]] = None,
    ) -> Tuple[str, Tuple[Any, ...]]:
        """Normalises one form value into a ``requests`` file tuple.

        Returns ``(field_name, (filename, fileobj[, content_type]))``. The
        ``requests`` library sets the multipart ``Content-Type`` (with boundary)
        from this tuple, so no literal ``Content-Type`` header is needed.

        Handles opened here for local paths are appended to ``opened`` so the
        caller can close them after the request (requests never closes
        caller-supplied file objects).
        """
        # ``requests``-style tuple: (filename, content[, content_type[, headers]]).
        if isinstance(value, tuple) and len(value) in (2, 3, 4):
            if len(value) == 2:
                return (field_name, (str(value[0]), value[1], "application/octet-stream"))
            return (field_name, value)

        # Raw binary content -- the filename defaults to the wire field name.
        if isinstance(value, (bytes, bytearray, memoryview)):
            return (field_name, (field_name, bytes(value), "application/octet-stream"))

        # File-like object -- use ``.name`` when present, else the field name.
        # Caller-owned streams are intentionally not closed by the SDK.
        if hasattr(value, "read"):
            filename = getattr(value, "name", None) or field_name
            return (field_name, (str(filename), value, "application/octet-stream"))

        # Local file path (str / pathlib.Path): the SDK owns this handle.
        handle = open(value, "rb")
        if opened is not None:
            opened.append(handle)
        return (
            field_name,
            (os.path.basename(str(value)), handle, "application/octet-stream"),
        )

    def _build_files(
        self, form: Dict[str, Any]
    ) -> Tuple[List[Any], List[Any]]:
        """Builds the multipart file list and the handles the caller must close."""
        files: List[Any] = []
        opened: List[Any] = []
        for field_name, value in form.items():
            if self._is_file_value(value):
                files.append(self._file_part(field_name, value, opened))
        return files, opened

    @staticmethod
    def _build_data(form: Dict[str, Any]) -> Dict[str, str]:
        """Collects non-file form fields for multipart ``data``."""
        data: Dict[str, str] = {}
        for field_name, value in form.items():
            if CellsCloudClient._is_file_value(value):
                continue
            if isinstance(value, (dict, list)):
                data[field_name] = json.dumps(value)
            elif value is not None:
                data[field_name] = str(value)
        return data

    #: HTTP status codes retried for idempotent methods when ``retries > 0``.
    _RETRYABLE_STATUS = (429, 500, 502, 503, 504)
    _IDEMPOTENT_METHODS = ("GET", "DELETE", "HEAD")

    def _send(
        self,
        request: RequestOption,
        url: str,
        headers: Dict[str, str],
        params: Optional[Dict[str, str]],
    ) -> "requests.Response":
        """Performs a single HTTP round-trip and returns the raw response."""
        method = request.get_method()
        json_body = request.get_json_body()
        form = request.get_multipart_form()

        if form:
            files, opened = self._build_files(form)
            data = self._build_data(form)
            # ``requests`` sets the multipart ``Content-Type`` together with its
            # boundary; a literal header would omit the boundary and break the
            # upload.
            headers.pop("Content-Type", None)
            # A request carrying both a multipart payload and a JSON body
            # attaches the body as a form field.
            if json_body is not None:
                data = data or {}
                body_field = self._body_field_name(request)
                data[body_field] = (
                    json.dumps(json_body, default=str)
                    if not isinstance(json_body, str)
                    else json_body
                )
            try:
                return self._session.request(
                    method,
                    url,
                    params=params,
                    headers=headers,
                    files=files or None,
                    data=data or None,
                    timeout=self.configuration.timeout,
                )
            finally:
                # requests does not close caller-supplied file objects; close
                # only the handles this call opened from local paths.
                for handle in opened:
                    try:
                        handle.close()
                    except OSError:
                        pass
        if json_body is not None:
            # ``json.dumps(..., default=str)`` so ``datetime``/``bytes`` values
            # (e.g. from a model's ``to_dict()``) serialise cleanly.
            payload = json.dumps(json_body, default=str)
            return self._session.request(
                method,
                url,
                params=params,
                headers=headers,
                data=payload,
                timeout=self.configuration.timeout,
            )
        return self._session.request(
            method,
            url,
            params=params,
            headers=headers,
            timeout=self.configuration.timeout,
        )

    def do(self, request: RequestOption) -> RichResponse:
        """Executes a single request and returns a :class:`RichResponse`.

        A stale OAuth2 token is refreshed automatically once when the API
        returns ``401``. Idempotent methods (GET/DELETE/HEAD) are retried on
        transient ``429``/``5xx`` responses when ``retries > 0``.

        Raises:
            SDKError: on authentication or transport failures.
            ApiException: for non-2xx responses when ``raise_on_error=True``.
        """
        method = request.get_method()
        path = request.get_path()
        url = self.configuration.get_base_url() + path

        params = self._to_query_string(request.get_query_parameters())

        last_error: Optional[Exception] = None
        attempts = max(1, self.configuration.retries + 1)
        refreshed = False
        # The OAuth2 token request bypasses ``do()`` (it posts directly to the
        # auth endpoint), so a 401 here is always a real API 401. ``refreshed``
        # bounds the refresh to a single retry.
        for attempt in range(attempts + 1):
            try:
                headers = self._authorization_headers()
                headers.update(self.configuration.header_parameters)
                headers.update(request.get_header_parameters())
                response = self._send(request, url, headers, params)
            except (requests.exceptions.ConnectionError, requests.exceptions.Timeout) as exc:
                last_error = exc
                if attempt + 1 < attempts:
                    time.sleep(0.5 * (attempt + 1))
                    continue
                break

            rich = RichResponse(
                status_code=response.status_code,
                headers=dict(response.headers),
                body=response.content,
            )

            # A 401 while we held a cached token: force a fresh token and retry
            # once (bounded by ``refreshed``).
            if rich.status_code == 401 and not refreshed and self._access_token:
                refreshed = True
                self._invalidate_token()
                continue

            # Idempotent methods: back off and retry transient 429/5xx.
            if (
                rich.status_code in self._RETRYABLE_STATUS
                and method in self._IDEMPOTENT_METHODS
                and attempt < attempts
            ):
                time.sleep(0.5 * (attempt + 1))
                continue

            if self.configuration.raise_on_error and not rich.is_success():
                raise ApiException(status_code=rich.status_code, body=rich.text())

            return rich

        raise SDKError(
            "Request to %s failed after %d attempt(s): %s"
            % (url, attempts, last_error or "unknown transport error")
        )

    @staticmethod
    def _body_field_name(request: RequestOption) -> str:
        """Best-effort name for the JSON body when attached to a multipart form."""
        for candidate in ("cellsDocuments", "protectWorkbookRequest", "data", "body"):
            if candidate in request.get_multipart_form():
                continue
            return candidate
        return "data"

    def do_batch(self, *requests: RequestOption) -> List[RichResponse]:
        """Executes several requests in order and returns their responses."""
        return [self.do(req) for req in requests]

    # ------------------------------------------------------------------ #
    # Storage helpers
    # ------------------------------------------------------------------ #
    def upload_file(
        self,
        local_path: str,
        remote_path: str,
        storage_name: Optional[str] = None,
    ) -> RichResponse:
        """Uploads a local file to cloud storage.

        Args:
            local_path: Path to the local file.
            remote_path: Destination path in cloud storage.
            storage_name: Optional storage name.

        Returns:
            The upload response.
        """
        if not os.path.isfile(local_path):
            raise ValueError("local file not found: %s" % local_path)

        from aspose.cells.cloud._internal.adapter import RequestAdapter
        from aspose.cells.cloud.requests.upload_file_request import UploadFileRequest

        request = UploadFileRequest(path=remote_path, upload_files=local_path)
        if storage_name:
            request.set_storage_name(storage_name)
        return self.do(RequestAdapter(request))

    def download_file(
        self,
        remote_path: str,
        storage_name: Optional[str] = None,
    ) -> RichResponse:
        """Downloads a file from cloud storage."""
        from aspose.cells.cloud._internal.adapter import RequestAdapter
        from aspose.cells.cloud.requests.download_file_request import DownloadFileRequest

        request = DownloadFileRequest(path=remote_path)
        if storage_name:
            request.set_storage_name(storage_name)
        return self.do(RequestAdapter(request))
