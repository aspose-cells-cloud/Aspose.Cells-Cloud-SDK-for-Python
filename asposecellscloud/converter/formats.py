# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="formats.py">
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

"""Target formats accepted by the conversion and export helpers."""

FORMAT_XLSX = "xlsx"
FORMAT_XLS = "xls"
FORMAT_XLSB = "xlsb"
FORMAT_ODS = "ods"
FORMAT_PDF = "pdf"
FORMAT_CSV = "csv"
FORMAT_TSV = "tsv"
FORMAT_JSON = "json"
FORMAT_HTML = "html"
FORMAT_XML = "xml"
FORMAT_MD = "md"
FORMAT_SVG = "svg"
FORMAT_PNG = "png"
FORMAT_JPEG = "jpeg"
FORMAT_DOCX = "docx"
FORMAT_PPTX = "pptx"
FORMAT_SQL = "sql"
FORMAT_TXT = "txt"

__all__ = [name for name in dir() if name.startswith("FORMAT_")]
