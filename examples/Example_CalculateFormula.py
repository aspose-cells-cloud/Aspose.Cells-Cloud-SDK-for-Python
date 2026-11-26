# <copyright company="Aspose" file="Example_CalculateFormula.py">
#   Copyright (c) 2026 Aspose.Cells Cloud
# </copyright>

"""Calculate formulas in a cloud workbook (generated request class).

Run from this directory:
    python Example_CalculateFormula.py
"""

from _common import client_from_env, data_path, do_request, ensure_folder, run
from aspose.cells.cloud.requests.post_workbook_calculate_formula_request import (
    PostWorkbookCalculateFormulaRequest,
)

FOLDER = "PythonSDKExamples"
NAME = "Book1.xlsx"


def main() -> None:
    client = client_from_env()
    ensure_folder(client, FOLDER)
    client.upload_file(str(data_path(NAME)), f"{FOLDER}/{NAME}")

    request = PostWorkbookCalculateFormulaRequest(name=NAME)
    request.set_folder(FOLDER)
    response = do_request(client, request)
    print("Calculate formula:", response.get_json())


run(main)
