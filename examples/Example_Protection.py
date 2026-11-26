# <copyright company="Aspose" file="Example_Protection.py">
#   Copyright (c) 2026 Aspose.Cells Cloud
# </copyright>

"""Protect and unprotect a cloud workbook.

Run from this directory:
    python Example_Protection.py
"""

from _common import client_from_env, data_path, do_request, ensure_folder, run
from aspose.cells.cloud.models import ProtectWorkbookRequest, Protection
from aspose.cells.cloud.requests.delete_un_protect_workbook_request import (
    DeleteUnProtectWorkbookRequest,
)
from aspose.cells.cloud.requests.post_protect_workbook_request import (
    PostProtectWorkbookRequest,
)

FOLDER = "PythonSDKExamples"
NAME = "Book1.xlsx"
PASSWORD = "ExampleSecret123!"


def main() -> None:
    client = client_from_env()
    ensure_folder(client, FOLDER)
    client.upload_file(str(data_path(NAME)), f"{FOLDER}/{NAME}")

    protect = PostProtectWorkbookRequest(
        name=NAME,
        protect_workbook_request=ProtectWorkbookRequest(
            protect_all_sheets=Protection(password=PASSWORD),
            protect_workbook_structure="All",
            encrypt_with_password=PASSWORD,
        ),
    )
    protect.set_folder(FOLDER)
    do_request(client, protect)
    print("Protected all sheets and the workbook structure.")

    unprotect = DeleteUnProtectWorkbookRequest(name=NAME, password=PASSWORD)
    unprotect.set_folder(FOLDER)
    do_request(client, unprotect)
    print("Removed the workbook protection.")


run(main)
