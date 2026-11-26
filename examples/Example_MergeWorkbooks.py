# <copyright company="Aspose" file="Example_MergeWorkbooks.py">
#   Copyright (c) 2026 Aspose.Cells Cloud
# </copyright>

"""Merge the worksheets of one workbook locally, and merge cloud workbooks.

Run from this directory:
    python Example_MergeWorkbooks.py
"""

from _common import (
    client_from_env,
    data_path,
    do_request,
    ensure_folder,
    output_path,
    run,
)
from aspose.cells.cloud.dataprocessing import merge_spreadsheet, out_format
from aspose.cells.cloud.datasource import FilePathSink, FilePathSource
from aspose.cells.cloud.requests.post_workbooks_merge_request import (
    PostWorkbooksMergeRequest,
)

FOLDER = "PythonSDKExamples"


def main() -> None:
    client = client_from_env()

    merge_spreadsheet(
        client,
        FilePathSource(data_path("EmployeeSalesSummary.xlsx")),
        FilePathSink(output_path("EmployeeSalesSummary-merged.xlsx")),
        [out_format("xlsx")],
    )
    print("Local merge written to examples/output/")

    ensure_folder(client, FOLDER)
    for name in ("Book1.xlsx", "BookText.xlsx"):
        client.upload_file(str(data_path(name)), f"{FOLDER}/{name}")

    request = PostWorkbooksMergeRequest(
        merge_with=f"{FOLDER}/BookText.xlsx", name="Book1.xlsx"
    )
    request.set_folder(FOLDER)
    do_request(client, request)

    merged = client.download_file(f"{FOLDER}/Book1.xlsx")
    output = output_path("Book1-merged.xlsx")
    output.write_bytes(merged.to_bytes())
    print("Cloud merge written to", output)


run(main)
