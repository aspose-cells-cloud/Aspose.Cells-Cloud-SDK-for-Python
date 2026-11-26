# <copyright company="Aspose" file="Example_WorksheetManagement.py">
#   Copyright (c) 2026 Aspose.Cells Cloud
# </copyright>

"""Create a workbook and add/rename/list worksheets.

Run from this directory:
    python Example_WorksheetManagement.py
"""

from _common import client_from_env, output_path, run
from aspose.cells.cloud.datasource import FilePathSink, FilePathSource
from aspose.cells.cloud.editor import (
    add_worksheet,
    create_spreadsheet,
    list_worksheets,
    rename_worksheet,
)


def main() -> None:
    client = client_from_env()
    created = output_path("created.xlsx")
    added = output_path("created-with-summary.xlsx")
    renamed = output_path("created-renamed.xlsx")

    create_spreadsheet(client, FilePathSink(created))
    add_worksheet(client, FilePathSource(created), FilePathSink(added), "Summary")
    rename_worksheet(
        client, FilePathSource(added), FilePathSink(renamed), "Summary", "Overview"
    )
    sheets = list_worksheets(client, FilePathSource(renamed))
    print("Worksheets:", [(sheet.name, sheet.type) for sheet in sheets])


run(main)
