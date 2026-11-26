# <copyright company="Aspose" file="Example_GetWorksheetCell.py">
#   Copyright (c) 2026 Aspose.Cells Cloud
# </copyright>

"""Read one cell from a cloud workbook (generated request class).

Run from this directory:
    python Example_GetWorksheetCell.py
"""

from _common import client_from_env, data_path, do_request, ensure_folder, run
from aspose.cells.cloud.requests.get_worksheet_cell_request import (
    GetWorksheetCellRequest,
)

FOLDER = "PythonSDKExamples"
NAME = "Book1.xlsx"


def main() -> None:
    client = client_from_env()
    ensure_folder(client, FOLDER)
    client.upload_file(str(data_path(NAME)), f"{FOLDER}/{NAME}")

    request = GetWorksheetCellRequest(
        cell_or_method_name="A1", name=NAME, sheet_name="Sheet1"
    )
    request.set_folder(FOLDER)
    response = do_request(client, request)
    print("Cell A1:", response.get_json())


run(main)
