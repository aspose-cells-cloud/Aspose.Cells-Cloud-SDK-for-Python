# --------------------------------------------------------------------------------------------------------------------
# <copyright company="Aspose" file="report.py">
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

"""AI report-analysis and calculation helpers (v4.0 API)."""

from __future__ import annotations

from typing import Any, Iterable, Optional

from aspose.cells.cloud._internal.options import Option, apply_options
from aspose.cells.cloud._internal.requests import load_request_class
from aspose.cells.cloud._internal.sdkutil import (
    do_checked,
    read_source,
    response_bytes,
    write_sink,
)


def report_analysis(client: Any, src: Any,
                    options: Optional[Iterable[Option]] = None):
    """Runs an AI report analysis and returns the raw response (markdown text)."""
    data = read_source(src)
    request_class = load_request_class("ReportAIAnalysis")
    request = request_class(spreadsheet=data)
    apply_options(request, options)
    return do_checked(client, request)


def summarize(client: Any, src: Any, sink: Any,
              options: Optional[Iterable[Option]] = None) -> None:
    """Generates an AI summary and writes the markdown text to ``sink``."""
    data = read_source(src)
    request_class = load_request_class("SummarizeSpreadsheet")
    request = request_class(spreadsheet=data)
    apply_options(request, options)

    response = do_checked(client, request)
    write_sink(sink, response_bytes(response))


def aggregate_by_color(client: Any, src: Any,
                       options: Optional[Iterable[Option]] = None):
    """Aggregates cells by color and returns the raw response."""
    data = read_source(src)
    request_class = load_request_class("AggregateCellsByColor")
    request = request_class(spreadsheet=data)
    apply_options(request, options)
    return do_checked(client, request)


def math_calculate(client: Any, src: Any, operation: str, value: str,
                   options: Optional[Iterable[Option]] = None):
    """Runs a math calculation over ``value`` and returns the raw response.

    ``operation`` is ``Add``, ``Minus``, ``Multiply``, ``Divide`` or
    ``Percentage``.
    """
    data = read_source(src)
    request_class = load_request_class("MathCalculate")
    request = request_class(operation=operation, spreadsheet=data, value=value)
    apply_options(request, options)
    return do_checked(client, request)


def calculate_formula(client: Any, src: Any, worksheet: str, formula: str,
                      options: Optional[Iterable[Option]] = None):
    """Evaluates a formula against a worksheet and returns the raw response."""
    data = read_source(src)
    request_class = load_request_class("CalculationFormula")
    request = request_class(
        formula=formula, spreadsheet=data, worksheet=worksheet)
    apply_options(request, options)
    return do_checked(client, request)


def categorize_spreadsheet(client: Any, src: Any, target_column: str,
                           options: Optional[Iterable[Option]] = None):
    """Classifies a column into logical groups and returns the raw response."""
    data = read_source(src)
    request_class = load_request_class("CategorizeSpreadsheet")
    request = request_class(spreadsheet=data, target_column=target_column)
    apply_options(request, options)
    return do_checked(client, request)


__all__ = [
    "aggregate_by_color",
    "calculate_formula",
    "categorize_spreadsheet",
    "math_calculate",
    "report_analysis",
    "summarize",
]
