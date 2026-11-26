# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="sdk_error.py">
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

"""Exception types raised by the Aspose.Cells Cloud SDK for Python."""

from typing import Optional


class SDKError(Exception):
    """Raised for SDK-level failures such as authentication or transport errors.

    Non-2xx HTTP responses are *not* raised by default: ``do()`` returns them
    as a :class:`~aspose.cells.cloud.rich_response.RichResponse` for the caller
    to inspect (``response.is_success()``). Set ``raise_on_error=True`` on the
    :class:`~aspose.cells.cloud.configuration.Configuration` to have the client
    raise :class:`ApiException` instead.

    Attributes:
        status_code (Optional[int]): HTTP status code, when available.
        body (Optional[str]): The raw response body, when available.
        message (str): A human-readable error description.
    """

    def __init__(
        self,
        message: str,
        status_code: Optional[int] = None,
        body: Optional[str] = None,
    ) -> None:
        self.message = message
        self.status_code = status_code
        self.body = body
        super().__init__(message)

    def __str__(self) -> str:  # pragma: no cover - trivial
        if self.status_code is not None:
            return "[%s] %s" % (self.status_code, self.message)
        return self.message


class ApiException(SDKError):
    """Raised when the Aspose Cloud API returns a non-2xx response.

    Raised by ``CellsCloudClient.do()`` only when ``raise_on_error=True`` is
    configured; by default non-2xx responses are returned to the caller.
    """

    def __init__(self, status_code: int, body: Optional[str] = None) -> None:
        message = "The Aspose Cloud API returned an error (HTTP %d)." % status_code
        if body:
            message = "%s Response body: %s" % (message, body[:512])
        super().__init__(message, status_code=status_code, body=body)


class AuthError(SDKError):
    """Raised when OAuth2 token acquisition fails."""


class InvalidArgumentException(ValueError):
    """Raised when a caller supplies an invalid local argument.

    This is kept as a distinct ``ValueError`` subclass so that callers may
    distinguish SDK validation failures from other ``ValueError`` instances.
    """
