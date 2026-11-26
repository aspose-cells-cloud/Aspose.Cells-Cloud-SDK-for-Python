# <copyright company="Aspose" file="_common.py">
#   Copyright (c) 2026 Aspose.Cells Cloud
# </copyright>

"""Shared helpers for the Python SDK examples.

The examples run from a checkout of ``sdks/python_sdk``; this module puts the
SDK root on ``sys.path`` before importing ``aspose.cells.cloud``. Credentials
come from the standard Cells Cloud environment variables.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

SDK_ROOT = Path(__file__).resolve().parents[1]
if str(SDK_ROOT) not in sys.path:
    sys.path.insert(0, str(SDK_ROOT))

from aspose.cells.cloud import CellsCloudClient  # noqa: E402
from aspose.cells.cloud._internal.adapter import RequestAdapter  # noqa: E402
from aspose.cells.cloud.requests.create_folder_request import (  # noqa: E402
    CreateFolderRequest,
)

DATA_DIR = Path(__file__).resolve().parent / "data"
OUTPUT_DIR = Path(__file__).resolve().parent / "output"


def data_path(name: str) -> Path:
    """Returns a fixture path under ``examples/data``."""
    return DATA_DIR / name


def output_path(name: str) -> Path:
    """Returns an output path under ``examples/output`` (created on demand)."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    return OUTPUT_DIR / name


def client_from_env() -> CellsCloudClient:
    """Builds a client from the Cells Cloud environment variables."""
    client_id = os.environ.get("CellsCloudClientId") or os.environ.get(
        "ProductClientId"
    )
    client_secret = os.environ.get(
        "CellsCloudClientSecret"
    ) or os.environ.get("ProductClientSecret")
    if not client_id or not client_secret:
        raise RuntimeError(
            "Set CellsCloudClientId and CellsCloudClientSecret "
            "(optionally CellsCloudApiBaseUrl) before running an example."
        )
    return CellsCloudClient(
        client_id,
        client_secret,
        os.environ.get("CellsCloudApiBaseUrl") or "https://api.aspose.cloud",
    )


def do_request(client: CellsCloudClient, request) -> object:
    """Executes a generated swagger-style request through the client."""
    return client.do(RequestAdapter(request))


def ensure_folder(client: CellsCloudClient, path: str) -> None:
    """Creates a cloud folder if it does not exist yet."""
    try:
        do_request(client, CreateFolderRequest(path=path))
    except Exception:
        pass


def run(main) -> None:
    """Runs an example body and reports failures without a traceback dump."""
    try:
        main()
    except Exception as exc:  # noqa: BLE001 - examples report all failures
        print("Error:", exc)
        raise SystemExit(1)
