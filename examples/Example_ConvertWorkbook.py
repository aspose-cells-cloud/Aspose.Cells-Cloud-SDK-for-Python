# <copyright company="Aspose" file="Example_ConvertWorkbook.py">
#   Copyright (c) 2026 Aspose.Cells Cloud
# </copyright>

"""Local conversions plus cloud workbook/worksheet export.

Run from this directory:
    python Example_ConvertWorkbook.py
"""

from _common import (
    client_from_env,
    data_path,
    ensure_folder,
    output_path,
    run,
)
from aspose.cells.cloud.converter import (
    FORMAT_CSV,
    FORMAT_PDF,
    convert,
    workbook,
    worksheet,
)
from aspose.cells.cloud.datasource import FilePathSink, FilePathSource
from aspose.cells.cloud.workbook_ref import WorkbookRef

FOLDER = "PythonSDKExamples"
NAME = "EmployeeSalesSummary.xlsx"


def main() -> None:
    client = client_from_env()
    source = lambda: FilePathSource(data_path(NAME))

    convert(client, source(), FilePathSink(output_path("EmployeeSalesSummary.pdf")),
            FORMAT_PDF)
    convert(client, source(), FilePathSink(output_path("EmployeeSalesSummary.csv")),
            FORMAT_CSV)

    ensure_folder(client, FOLDER)
    client.upload_file(str(data_path(NAME)), f"{FOLDER}/{NAME}")
    ref = WorkbookRef(NAME, FOLDER)
    workbook(client, ref, FilePathSink(output_path("EmployeeSalesSummary-cloud.pdf")),
             FORMAT_PDF)
    worksheet(client, ref, "Sales",
              FilePathSink(output_path("EmployeeSalesSummary-Sales.pdf")),
              FORMAT_PDF)
    print("Local and cloud conversions written to examples/output/")


run(main)
