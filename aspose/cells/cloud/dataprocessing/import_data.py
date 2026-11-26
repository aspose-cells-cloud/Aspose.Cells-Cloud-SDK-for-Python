# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="import_data.py">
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

"""Import helpers that merge a data file into a template spreadsheet."""

from __future__ import annotations

from typing import Any, Iterable, Optional

from aspose.cells.cloud._internal.options import Option, apply_options
from aspose.cells.cloud._internal.requests import load_request_class
from aspose.cells.cloud._internal.sdkutil import (
    do_checked,
    read_source,
    require,
    response_bytes,
    write_sink,
)


def _import(client: Any, operation: str, datafile: Any, template: Any,
            sink: Any, worksheet: str, startcell: str,
            options: Optional[Iterable[Option]]) -> None:
    require(worksheet, "worksheet is required")
    require(startcell, "start cell is required")

    data = read_source(datafile)
    template_data = read_source(template)

    request_class = load_request_class(operation)
    request = request_class(
        datafile=data,
        spreadsheet=template_data,
        startcell=startcell,
        worksheet=worksheet,
    )
    apply_options(request, options)

    response = do_checked(client, request)
    write_sink(sink, response_bytes(response))


def import_xml(client: Any, datafile: Any, template: Any, sink: Any,
               worksheet: str, startcell: str,
               options: Optional[Iterable[Option]] = None) -> None:
    """Imports XML data into a template spreadsheet at ``worksheet``/``startcell``."""
    _import(client, "ImportXMLDataIntoSpreadsheet", datafile, template, sink,
            worksheet, startcell, options)


def import_json(client: Any, datafile: Any, template: Any, sink: Any,
                worksheet: str, startcell: str,
                options: Optional[Iterable[Option]] = None) -> None:
    """Imports JSON data into a template spreadsheet at ``worksheet``/``startcell``."""
    _import(client, "ImportJSONDataIntoSpreadsheet", datafile, template, sink,
            worksheet, startcell, options)


def import_csv(client: Any, datafile: Any, template: Any, sink: Any,
               worksheet: str, startcell: str,
               options: Optional[Iterable[Option]] = None) -> None:
    """Imports CSV data into a template spreadsheet at ``worksheet``/``startcell``."""
    _import(client, "ImportCSVDataIntoSpreadsheet", datafile, template, sink,
            worksheet, startcell, options)


def import_data(client: Any, datafile: Any, template: Any, sink: Any,
                worksheet: str, startcell: str,
                options: Optional[Iterable[Option]] = None) -> None:
    """Imports data whose format the server infers into a template spreadsheet."""
    _import(client, "ImportDataIntoSpreadsheet", datafile, template, sink,
            worksheet, startcell, options)


__all__ = ["import_csv", "import_data", "import_json", "import_xml"]
