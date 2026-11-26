# <copyright company="Aspose" file="Example_SplitWorkbook.py">
#   Copyright (c) 2026 Aspose.Cells Cloud
# </copyright>

"""Split a workbook locally (zip result) and into a cloud folder.

Run from this directory:
    python Example_SplitWorkbook.py
"""

from _common import (
    client_from_env,
    data_path,
    ensure_folder,
    output_path,
    run,
)
from aspose.cells.cloud.dataprocessing import (
    out_format,
    split_remote_spreadsheet,
    split_spreadsheet,
    to as split_to,
)
from aspose.cells.cloud.datasource import FilePathSink, FilePathSource
from aspose.cells.cloud.workbook_ref import WorkbookRef

FOLDER = "PythonSDKExamples"
NAME = "EmployeeSalesSummary.xlsx"
OUT_FOLDER = f"{FOLDER}/Split"


def main() -> None:
    client = client_from_env()

    split_spreadsheet(
        client,
        FilePathSource(data_path(NAME)),
        FilePathSink(output_path("EmployeeSalesSummary-split.zip")),
        [out_format("pdf"), split_to(3)],
    )
    print("Local split zip written to examples/output/")

    ensure_folder(client, FOLDER)
    ensure_folder(client, OUT_FOLDER)
    client.upload_file(str(data_path(NAME)), f"{FOLDER}/{NAME}")

    response = split_remote_spreadsheet(
        client,
        WorkbookRef(NAME, FOLDER),
        OUT_FOLDER,
        [out_format("pdf"), split_to(3)],
    )
    print("Cloud split result:", response.get_json())


run(main)
