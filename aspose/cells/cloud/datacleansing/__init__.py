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

"""Data-cleansing facades: remove blank rows, columns, sheets and duplicates."""

from aspose.cells.cloud.datacleansing.cleanse import (
    remove_blank_columns,
    remove_blank_rows,
    remove_blank_worksheets,
    remove_duplicates,
)
from aspose.cells.cloud.datacleansing.options import (
    Option,
    common_parameter,
    out_path,
    out_storage_name,
    password,
    query_parameter,
    query_parameters,
    range_,
    raw,
    region,
    table,
    worksheet,
)

__all__ = [
    "Option",
    "common_parameter",
    "out_path",
    "out_storage_name",
    "password",
    "query_parameter",
    "query_parameters",
    "range_",
    "raw",
    "region",
    "remove_blank_columns",
    "remove_blank_rows",
    "remove_blank_worksheets",
    "remove_duplicates",
    "table",
    "worksheet",
]
