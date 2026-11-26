# <copyright company="Aspose" file="Example_StorageManagement.py">
#   Copyright (c) 2026 Aspose.Cells Cloud
# </copyright>

"""Cloud storage: upload, list, download and delete a file.

Run from this directory:
    python Example_StorageManagement.py
"""

from _common import (
    client_from_env,
    data_path,
    do_request,
    ensure_folder,
    output_path,
    run,
)
from aspose.cells.cloud.requests.delete_file_request import DeleteFileRequest
from aspose.cells.cloud.requests.get_files_list_request import (
    GetFilesListRequest,
)

FOLDER = "PythonSDKExamples"
REMOTE = f"{FOLDER}/Book1.xlsx"


def main() -> None:
    client = client_from_env()
    ensure_folder(client, FOLDER)

    client.upload_file(str(data_path("Book1.xlsx")), REMOTE)
    print("Uploaded Book1.xlsx to", REMOTE)

    listing_request = GetFilesListRequest()
    listing_request.set_path(FOLDER)
    listing = do_request(client, listing_request)
    print("Files in the folder:", listing.get_json())

    downloaded = client.download_file(REMOTE)
    output = output_path("Book1-downloaded.xlsx")
    output.write_bytes(downloaded.to_bytes())
    print("Downloaded to", output)

    do_request(client, DeleteFileRequest(path=REMOTE))
    print("Deleted", REMOTE)


run(main)
