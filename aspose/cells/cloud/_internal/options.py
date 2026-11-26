# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="options.py">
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

"""Functional options shared by the convenience facade packages."""

from __future__ import annotations

import json
import re
from typing import Any, Callable, Dict, Iterable, Optional

#: A single option mutates a generated request object in place.
Option = Callable[[Any], None]


def _snake_case(name: str) -> str:
    s1 = re.sub("(.)([A-Z][a-z]+)", r"\1_\2", name)
    return re.sub("([a-z0-9])([A-Z])", r"\1_\2", s1).lower()


def common_parameter(name: str, value: Any) -> Option:
    """Sets a spec-defined optional parameter on a generated request.

    The parameter is matched against the request's generated setters (or
    attributes) using the snake_case form of the wire name. Parameters without
    a dedicated slot fall back to the request's extra-query-parameter support.
    """

    def apply(request: Any) -> None:
        attribute = _snake_case(name)
        # ``from`` and ``to`` are special-cased by the generator, which emits
        # attributes such as ``from_`` / ``to_``.
        for candidate in (attribute, attribute + "_"):
            setter = getattr(request, "set_" + candidate, None)
            if callable(setter):
                setter(value)
                return
            if hasattr(request, candidate):
                setattr(request, candidate, value)
                return
        expand = getattr(request, "set_expand_query_parameter", None)
        if callable(expand):
            expand(name, value)
            return
        setattr(request, attribute, value)

    return apply


def query_parameter(name: str, value: Any) -> Option:
    """Appends an implicit query parameter to the request URL."""

    def apply(request: Any) -> None:
        expand = getattr(request, "set_expand_query_parameter", None)
        if not callable(expand):
            raise TypeError("request does not support extra query parameters")
        expand(name, value)

    return apply


def query_parameters(params: Dict[str, Any]) -> Option:
    """Appends several implicit query parameters."""

    def apply(request: Any) -> None:
        for name, value in params.items():
            query_parameter(name, value)(request)

    return apply


def raw(*options: Option) -> Option:
    """Combines several options into one."""

    def apply(request: Any) -> None:
        for option in options:
            option(request)

    return apply


def apply_options(request: Any, options: Optional[Iterable[Option]]) -> None:
    """Applies every option to ``request``.

    ``options`` may be a single callable for convenience.
    """
    if options is None:
        return
    if callable(options):
        options(request)
        return
    for option in options:
        if option is not None:
            option(request)


def save_options(value: Any) -> Option:
    """Serializes a SaveOptions model/dict into the ``SaveOptions`` parameter."""
    if hasattr(value, "attribute_map"):
        from aspose.cells.cloud._internal.serializer import Serializer

        value = Serializer().sanitize_for_serialization(value)
    elif hasattr(value, "to_dict") and callable(value.to_dict):
        value = value.to_dict()
    text = value if isinstance(value, str) else json.dumps(value, default=str)
    return query_parameter("SaveOptions", text)
