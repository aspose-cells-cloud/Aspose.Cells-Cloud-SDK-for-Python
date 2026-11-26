# <copyright company="Aspose" file="Example_QuickStart.py">
#   Copyright (c) 2026 Aspose.Cells Cloud
# </copyright>

"""Quick start: convert a local workbook to PDF.

Run from this directory:
    python Example_QuickStart.py
"""

from _common import client_from_env, data_path, output_path, run
from aspose.cells.cloud.converter import FORMAT_PDF, convert
from aspose.cells.cloud.datasource import FilePathSink, FilePathSource


def main() -> None:
    client = client_from_env()
    output = output_path("EmployeeSalesSummary.pdf")
    convert(
        client,
        FilePathSource(data_path("EmployeeSalesSummary.xlsx")),
        FilePathSink(output),
        FORMAT_PDF,
    )
    print("Converted EmployeeSalesSummary.xlsx to", output)


run(main)
