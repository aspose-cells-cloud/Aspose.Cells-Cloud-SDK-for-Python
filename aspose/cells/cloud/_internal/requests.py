# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="requests.py">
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

"""Loads generated request classes from ``aspose/cells/cloud/requests``.

Request modules are loaded directly by file path so facade imports stay
independent of the generated package's ``__init__.py``.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path
from typing import Dict, Type

_CACHE: Dict[str, Type] = {}
_REQUESTS_DIR: Path | None = None


def to_snake_case(name: str) -> str:
    """Converts ``PascalCase`` to ``snake_case`` (matches the generator)."""
    s1 = re.sub("(.)([A-Z][a-z]+)", r"\1_\2", name)
    return re.sub("([a-z0-9])([A-Z])", r"\1_\2", s1).lower()


def requests_dir() -> Path:
    """Returns the generated ``aspose/cells/cloud/requests`` directory."""
    global _REQUESTS_DIR
    if _REQUESTS_DIR is not None and _REQUESTS_DIR.is_dir():
        return _REQUESTS_DIR

    package_dir = Path(__file__).resolve().parents[1]
    candidates = [package_dir / "requests"]
    candidates.extend(
        Path(entry) / "aspose" / "cells" / "cloud" / "requests"
        for entry in sys.path if entry
    )
    for candidate in candidates:
        if candidate.is_dir():
            _REQUESTS_DIR = candidate
            return candidate
    raise RuntimeError(
        "generated aspose/cells/cloud/requests directory not found; expected "
        "it inside the aspose.cells.cloud package"
    )


def load_request_class(operation_name: str) -> Type:
    """Loads ``<OperationName>Request`` from ``requests/<operation>_request.py``."""
    cached = _CACHE.get(operation_name)
    if cached is not None:
        return cached

    file_name = to_snake_case(operation_name) + "_request.py"
    path = requests_dir() / file_name
    if not path.is_file():
        raise RuntimeError("generated request module missing: %s" % file_name)

    module_name = "_aspose_cells_cloud_request_" + to_snake_case(operation_name)
    module = sys.modules.get(module_name)
    if module is None:
        spec = importlib.util.spec_from_file_location(module_name, str(path))
        if spec is None or spec.loader is None:
            raise RuntimeError("cannot load generated request module: %s" % path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        spec.loader.exec_module(module)

    request_class = getattr(module, operation_name + "Request")
    _CACHE[operation_name] = request_class
    return request_class
