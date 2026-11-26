# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="__init__.py">
#   Copyright (c) 2026 Aspose.Cells Cloud
# </copyright>
# <summary>
#   Permission is hereby granted, free of charge, to any person obtaining a copy
#  of this software and associated documentation files (the "Software"), to deal
#  in the Software without restriction, including without limitation the rights
#  to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
#  copies of the Software, and to permit persons to whom the Software is
#  furnished to do so, subject to the following conditions:
# 
#  The above copyright notice and this permission notice shall be included in all
#  copies or substantial portions of the Software.
# 
#  THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
#  IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
#  FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
#  AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
#  LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
#  OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
#  SOFTWARE.
# </summary>
# --------------------------------------------------------------------------------------------------------------------

"""Aspose.Cells Cloud SDK for Python.

A client library for the Aspose.Cells Cloud REST API: create, edit, convert,
merge, split, protect, and process Excel/XLSX documents in cloud storage.

Typical usage::

    from asposecellscloud import CellsCloudClient
    from asposecellscloud.requests.get_workbook_request import GetWorkbookRequest

    client = CellsCloudClient(client_id, client_secret)
    response = client.do(GetWorkbookRequest(name="Book1.xlsx"))
"""

from asposecellscloud.configuration import Configuration
from asposecellscloud.request_option import RequestOption
from asposecellscloud.rich_response import RichResponse
from asposecellscloud.sdk_error import ApiException, AuthError, SDKError
from asposecellscloud.cells_cloud_client import CellsCloudClient
from asposecellscloud.file_source import FileSource
from asposecellscloud.version import API_VERSION, __version__

__all__ = [
    "ApiException",
    "AuthError",
    "API_VERSION",
    "CellsCloudClient",
    "Configuration",
    "FileSource",
    "RequestOption",
    "RichResponse",
    "SDKError",
    "__version__",
]
