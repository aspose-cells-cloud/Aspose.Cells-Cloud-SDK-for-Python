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

"""Data-processing facades: import, merge and split spreadsheets."""

from aspose.cells.cloud.dataprocessing.import_data import (
    import_csv,
    import_data,
    import_json,
    import_xml,
)
from aspose.cells.cloud.dataprocessing.merge import (
    merge_remote_spreadsheet,
    merge_spreadsheet,
)
from aspose.cells.cloud.dataprocessing.options import (
    Option,
    common_parameter,
    convert_numeric_data,
    fonts_location,
    from_,
    insert,
    merge_in_one_sheet,
    out_format,
    out_path,
    out_storage_name,
    password,
    query_parameter,
    query_parameters,
    raw,
    region,
    splitter,
    to,
)
from aspose.cells.cloud.dataprocessing.split import (
    split_remote_spreadsheet,
    split_spreadsheet,
)

__all__ = [
    "Option",
    "common_parameter",
    "convert_numeric_data",
    "fonts_location",
    "from_",
    "import_csv",
    "import_data",
    "import_json",
    "import_xml",
    "insert",
    "merge_in_one_sheet",
    "merge_remote_spreadsheet",
    "merge_spreadsheet",
    "out_format",
    "out_path",
    "out_storage_name",
    "password",
    "query_parameter",
    "query_parameters",
    "raw",
    "region",
    "split_remote_spreadsheet",
    "split_spreadsheet",
    "splitter",
    "to",
]
