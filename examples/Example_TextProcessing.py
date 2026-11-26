# <copyright company="Aspose" file="Example_TextProcessing.py">
#   Copyright (c) 2026 Aspose.Cells Cloud
# </copyright>

"""Replace text in a local workbook and in a cloud workbook.

Run from this directory:
    python Example_TextProcessing.py
"""

from _common import (
    client_from_env,
    data_path,
    ensure_folder,
    output_path,
    run,
)
from aspose.cells.cloud.datasource import FilePathSink, FilePathSource
from aspose.cells.cloud.searcher import replace, replace_workbook
from aspose.cells.cloud.workbook_ref import WorkbookRef

FOLDER = "PythonSDKExamples"
NAME = "BookText.xlsx"


def main() -> None:
    client = client_from_env()

    replace(
        client,
        FilePathSource(data_path(NAME)),
        FilePathSink(output_path("BookText-replaced.xlsx")),
        "Bike",
        "Cycling",
    )
    print("Local replacement written to examples/output/")

    ensure_folder(client, FOLDER)
    client.upload_file(str(data_path(NAME)), f"{FOLDER}/{NAME}")
    replace_workbook(client, WorkbookRef(NAME, FOLDER), "Bike", "Cycling")

    updated = client.download_file(f"{FOLDER}/{NAME}")
    output = output_path("BookText-cloud-replaced.xlsx")
    output.write_bytes(updated.to_bytes())
    print("Cloud replacement downloaded to", output)


run(main)
