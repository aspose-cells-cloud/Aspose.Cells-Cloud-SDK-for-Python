# coding: utf-8
"""
<copyright company="Aspose" file="PutConvertWorkbookRequest.py">
  Copyright (c) 2026 Aspose.Cells Cloud
</copyright>
<summary>
 Permission is hereby granted, free of charge, to any person obtaining a copy
 of this software and associated documentation files (the "Software"), to deal
 in the Software without restriction, including without limitation the rights
 to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
 copies of the Software, and to permit persons to whom the Software is
 furnished to do so, subject to the following conditions:

 The above copyright notice and this permission notice shall be included in all
 copies or substantial portions of the Software.

 THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
 IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
 FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
 AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
 LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
 OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
 SOFTWARE.
</summary>
"""

from urllib.parse import quote

class PutConvertWorkbookRequest(object):

    def __init__(self, file=None, format=None):
        self.file = file
        self.format = format
        self.auto_columns_fit = None
        self.auto_rows_fit = None
        self.check_excel_restriction = None
        self.fonts_location = None
        self.one_page_per_sheet = None
        self.out_path = None
        self.page_index = None
        self.page_tall_fit_on_per_sheet = None
        self.page_wide_fit_on_per_sheet = None
        self.password = None
        self.region = None
        self.sheet_name = None
        self.storage_name = None
        self.stream_format = None
        self.expand_query_parameters = {}

    def set_auto_columns_fit(self, value):
        self.auto_columns_fit = value

    def set_auto_rows_fit(self, value):
        self.auto_rows_fit = value

    def set_check_excel_restriction(self, value):
        self.check_excel_restriction = value

    def set_fonts_location(self, value):
        self.fonts_location = value

    def set_one_page_per_sheet(self, value):
        self.one_page_per_sheet = value

    def set_out_path(self, value):
        self.out_path = value

    def set_page_index(self, value):
        self.page_index = value

    def set_page_tall_fit_on_per_sheet(self, value):
        self.page_tall_fit_on_per_sheet = value

    def set_page_wide_fit_on_per_sheet(self, value):
        self.page_wide_fit_on_per_sheet = value

    def set_password(self, value):
        self.password = value

    def set_region(self, value):
        self.region = value

    def set_sheet_name(self, value):
        self.sheet_name = value

    def set_storage_name(self, value):
        self.storage_name = value

    def set_stream_format(self, value):
        self.stream_format = value

    def set_expand_query_parameter(self, query_name, query_value):
        self.expand_query_parameters[query_name] = query_value

    def create_http_request(self, api_client):

        collection_formats = {}

        path_params = {}
        query_params = []
        if self.format is not None:
            query_params.append(('format', api_client.sanitize_for_serialization(self.format)))
        if self.password is not None:
            query_params.append(('password', api_client.sanitize_for_serialization(self.password)))
        if self.out_path is not None:
            query_params.append(('outPath', api_client.sanitize_for_serialization(self.out_path)))
        if self.storage_name is not None:
            query_params.append(('storageName', api_client.sanitize_for_serialization(self.storage_name)))
        if self.check_excel_restriction is not None:
            query_params.append(('checkExcelRestriction', api_client.sanitize_for_serialization(self.check_excel_restriction)))
        if self.stream_format is not None:
            query_params.append(('streamFormat', api_client.sanitize_for_serialization(self.stream_format)))
        if self.region is not None:
            query_params.append(('region', api_client.sanitize_for_serialization(self.region)))
        if self.page_wide_fit_on_per_sheet is not None:
            query_params.append(('pageWideFitOnPerSheet', api_client.sanitize_for_serialization(self.page_wide_fit_on_per_sheet)))
        if self.page_tall_fit_on_per_sheet is not None:
            query_params.append(('pageTallFitOnPerSheet', api_client.sanitize_for_serialization(self.page_tall_fit_on_per_sheet)))
        if self.sheet_name is not None:
            query_params.append(('sheetName', api_client.sanitize_for_serialization(self.sheet_name)))
        if self.page_index is not None:
            query_params.append(('pageIndex', api_client.sanitize_for_serialization(self.page_index)))
        if self.one_page_per_sheet is not None:
            query_params.append(('onePagePerSheet', api_client.sanitize_for_serialization(self.one_page_per_sheet)))
        if self.auto_rows_fit is not None:
            query_params.append(('AutoRowsFit', api_client.sanitize_for_serialization(self.auto_rows_fit)))
        if self.auto_columns_fit is not None:
            query_params.append(('AutoColumnsFit', api_client.sanitize_for_serialization(self.auto_columns_fit)))
        if self.fonts_location is not None:
            query_params.append(('FontsLocation', api_client.sanitize_for_serialization(self.fonts_location)))
        if self.expand_query_parameters is not None:
            for key, value in self.expand_query_parameters.items():
                query_params.append((key, value))

        header_params = {}
        header_params['x-aspose-client'] = 'python sdk';
        header_params['x-aspose-client-version'] = '26.9';

        form_params = []
        local_var_files = {}
        if self.file:
            local_var_files['File'] = self.file

        body_params = None
        # HTTP header `Accept`
        header_params['Accept'] = api_client.\
            select_header_accept(['application/json'])

        # HTTP header `Content-Type`
        header_params['Content-Type'] = api_client.\
            select_header_content_type(['multipart/form-data'])


        # Authentication setting
        auth_settings = []
        resource_path =  "v3.0/cells/convert"
        # path parameters
        if path_params:
            path_params = api_client.sanitize_for_serialization(path_params)
            path_params = api_client.parameters_to_tuples(path_params, collection_formats)
            for k, v in path_params:
                # specified safe chars, encode everything
                resource_path = resource_path.replace('{%s}' % k, quote(str(v), safe='/'))
        return {
                "method": "PUT",
                "path":resource_path,
                "query_params": query_params,
                "header_params": header_params,
                "form_params": form_params,
                "files":local_var_files,
                "auth_settings":auth_settings,
                "body": body_params,
                "collection_formats": collection_formats,
                "response_type": 'str'
        }
