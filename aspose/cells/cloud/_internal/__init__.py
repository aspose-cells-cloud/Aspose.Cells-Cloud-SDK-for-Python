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

"""Internal helpers shared by the convenience facade packages.

This package is an implementation detail: its API may change at any time.
"""

from aspose.cells.cloud._internal.options import (
    Option,
    apply_options,
    common_parameter,
    query_parameter,
    query_parameters,
)
from aspose.cells.cloud._internal.requests import load_request_class
from aspose.cells.cloud._internal.sdkutil import (
    do_checked,
    read_source,
    split_workbook_ref,
    workbook_params,
    write_sink,
)

__all__ = [
    "Option",
    "apply_options",
    "common_parameter",
    "do_checked",
    "load_request_class",
    "query_parameter",
    "query_parameters",
    "read_source",
    "split_workbook_ref",
    "workbook_params",
    "write_sink",
]
