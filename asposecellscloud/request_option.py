# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="request_option.py">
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

"""Abstract base class for every API request in the SDK."""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional


class RequestOption(ABC):
    """The interface every request class implements.

    A request knows how to describe itself to the HTTP layer: the verb, the
    path (with placeholders already substituted), query parameters, headers,
    an optional JSON body, and an optional multipart form payload.
    """

    @abstractmethod
    def get_method(self) -> str:
        """Returns the HTTP verb as an uppercase string (GET/POST/PUT/DELETE)."""

    @abstractmethod
    def get_path(self) -> str:
        """Returns the request path with every ``{param}`` already substituted
        and URL-encoded."""

    def get_query_parameters(self) -> Dict[str, str]:
        """Returns the query string parameters (name -> value)."""
        return {}

    def get_header_parameters(self) -> Dict[str, str]:
        """Returns request-specific headers (notably ``Content-Type``)."""
        return {}

    def get_json_body(self) -> Optional[Any]:
        """Returns the JSON-serializable request body, or ``None``."""
        return None

    def get_multipart_form(self) -> Optional[Dict[str, Any]]:
        """Returns the multipart form fields (name -> value), or ``None``.

        File upload fields map the parameter name to a local file path.
        """
        return None
