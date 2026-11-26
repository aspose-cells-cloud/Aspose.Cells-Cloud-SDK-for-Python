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

"""Spreadsheet conversion and export facades.

Example::

    from aspose.cells.cloud import CellsCloudClient
    from aspose.cells.cloud.converter import convert_to_pdf, password
    from aspose.cells.cloud.datasource import FilePathSink, FilePathSource

    client = CellsCloudClient(client_id, client_secret)
    convert_to_pdf(client, FilePathSource("Book1.xlsx"),
                   FilePathSink("Book1.pdf"), options=[password("secret")])
"""

from aspose.cells.cloud.converter.conversion import (
    convert,
    convert_to_csv,
    convert_to_docx,
    convert_to_html,
    convert_to_json,
    convert_to_pdf,
    convert_to_png,
    convert_to_sql,
    convert_to_xlsx,
    workbook,
    workbook_export,
    worksheet,
    worksheet_export,
)
from aspose.cells.cloud.converter.formats import (
    FORMAT_CSV,
    FORMAT_DOCX,
    FORMAT_HTML,
    FORMAT_JPEG,
    FORMAT_JSON,
    FORMAT_MD,
    FORMAT_ODS,
    FORMAT_PDF,
    FORMAT_PNG,
    FORMAT_PPTX,
    FORMAT_SQL,
    FORMAT_SVG,
    FORMAT_TSV,
    FORMAT_TXT,
    FORMAT_XLS,
    FORMAT_XLSB,
    FORMAT_XLSX,
    FORMAT_XML,
)
from aspose.cells.cloud.converter.options import (
    Option,
    auto_columns_fit,
    auto_rows_fit,
    check_excel_restriction,
    common_parameter,
    folder,
    fonts_location,
    one_page_per_sheet,
    out_path,
    out_storage_name,
    password,
    query_parameter,
    query_parameters,
    raw,
    region,
    save_options,
    storage_name,
)

__all__ = [
    "FORMAT_CSV",
    "FORMAT_DOCX",
    "FORMAT_HTML",
    "FORMAT_JPEG",
    "FORMAT_JSON",
    "FORMAT_MD",
    "FORMAT_ODS",
    "FORMAT_PDF",
    "FORMAT_PNG",
    "FORMAT_PPTX",
    "FORMAT_SQL",
    "FORMAT_SVG",
    "FORMAT_TSV",
    "FORMAT_TXT",
    "FORMAT_XLS",
    "FORMAT_XLSB",
    "FORMAT_XLSX",
    "FORMAT_XML",
    "Option",
    "auto_columns_fit",
    "auto_rows_fit",
    "check_excel_restriction",
    "common_parameter",
    "convert",
    "convert_to_csv",
    "convert_to_docx",
    "convert_to_html",
    "convert_to_json",
    "convert_to_pdf",
    "convert_to_png",
    "convert_to_sql",
    "convert_to_xlsx",
    "folder",
    "fonts_location",
    "one_page_per_sheet",
    "out_path",
    "out_storage_name",
    "password",
    "query_parameter",
    "query_parameters",
    "raw",
    "region",
    "save_options",
    "storage_name",
    "workbook",
    "workbook_export",
    "worksheet",
    "worksheet_export",
]
