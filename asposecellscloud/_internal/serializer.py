# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="serializer.py">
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

"""Serializer used when a generated request builds its HTTP description."""

from __future__ import annotations

from typing import Any


class Serializer:
    """Minimal stand-in for the swagger-generated ``api_client``.

    Generated request classes call ``create_http_request(api_client)`` and rely
    on four methods. Only the serialization of generated model objects is
    non-trivial: models expose an ``attribute_map`` from Python attribute names
    to wire names.
    """

    def sanitize_for_serialization(self, data: Any) -> Any:
        if isinstance(data, dict):
            return {
                key: self.sanitize_for_serialization(value)
                for key, value in data.items()
            }
        if isinstance(data, (list, tuple)):
            return [self.sanitize_for_serialization(value) for value in data]
        attribute_map = getattr(data, "attribute_map", None)
        if attribute_map:
            serialized = {}
            for attribute, wire_name in attribute_map.items():
                value = getattr(data, attribute, None)
                if value is not None:
                    serialized[wire_name] = self.sanitize_for_serialization(value)
            return serialized
        to_dict = getattr(data, "to_dict", None)
        if callable(to_dict):
            try:
                return self.sanitize_for_serialization(to_dict())
            except TypeError:
                pass
        return data

    def parameters_to_tuples(self, params: Any, collection_formats: Any) -> list:
        if isinstance(params, dict):
            return list(params.items())
        return list(params)

    def select_header_accept(self, accepts: list) -> str:
        return ", ".join(accepts)

    def select_header_content_type(self, content_types: list) -> str:
        return content_types[0]
