# coding: utf-8
"""
<copyright company="Aspose" file="GenerateBatchReportRequest.py">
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

class GenerateBatchReportRequest(object):

    def __init__(self, data=None, template=None):
        self.data = data
        self.template = template
        self.auto_columns_fit = None
        self.auto_rows_fit = None
        self.filename = None
        self.format = None
        self.mode = None
        self.out_path = None
        self.out_storage_name = None
        self.password = None
        self.region = None
        self.report_object_name = None
        self.sheet_name = None
        self.zip_output = None
        self.expand_query_parameters = {}

    def set_auto_columns_fit(self, value):
        self.auto_columns_fit = value

    def set_auto_rows_fit(self, value):
        self.auto_rows_fit = value

    def set_filename(self, value):
        self.filename = value

    def set_format(self, value):
        self.format = value

    def set_mode(self, value):
        self.mode = value

    def set_out_path(self, value):
        self.out_path = value

    def set_out_storage_name(self, value):
        self.out_storage_name = value

    def set_password(self, value):
        self.password = value

    def set_region(self, value):
        self.region = value

    def set_report_object_name(self, value):
        self.report_object_name = value

    def set_sheet_name(self, value):
        self.sheet_name = value

    def set_zip_output(self, value):
        self.zip_output = value

    def set_expand_query_parameter(self, query_name, query_value):
        self.expand_query_parameters[query_name] = query_value

    def create_http_request(self, api_client):

        collection_formats = {}

        path_params = {}
        query_params = []
        if self.format is not None:
            query_params.append(('format', api_client.sanitize_for_serialization(self.format)))
        if self.mode is not None:
            query_params.append(('mode', api_client.sanitize_for_serialization(self.mode)))
        if self.zip_output is not None:
            query_params.append(('zipOutput', api_client.sanitize_for_serialization(self.zip_output)))
        if self.report_object_name is not None:
            query_params.append(('reportObjectName', api_client.sanitize_for_serialization(self.report_object_name)))
        if self.filename is not None:
            query_params.append(('filename', api_client.sanitize_for_serialization(self.filename)))
        if self.sheet_name is not None:
            query_params.append(('sheetName', api_client.sanitize_for_serialization(self.sheet_name)))
        if self.out_path is not None:
            query_params.append(('outPath', api_client.sanitize_for_serialization(self.out_path)))
        if self.out_storage_name is not None:
            query_params.append(('outStorageName', api_client.sanitize_for_serialization(self.out_storage_name)))
        if self.auto_rows_fit is not None:
            query_params.append(('AutoRowsFit', api_client.sanitize_for_serialization(self.auto_rows_fit)))
        if self.auto_columns_fit is not None:
            query_params.append(('AutoColumnsFit', api_client.sanitize_for_serialization(self.auto_columns_fit)))
        if self.region is not None:
            query_params.append(('region', api_client.sanitize_for_serialization(self.region)))
        if self.password is not None:
            query_params.append(('password', api_client.sanitize_for_serialization(self.password)))
        if self.expand_query_parameters is not None:
            for key, value in self.expand_query_parameters.items():
                query_params.append((key, value))

        header_params = {}
        header_params['x-aspose-client'] = 'python sdk';
        header_params['x-aspose-client-version'] = '26.9';

        form_params = []
        local_var_files = {}
        if self.data:
            local_var_files['data'] = self.data
        if self.template:
            local_var_files['template'] = self.template

        body_params = None
        # HTTP header `Accept`
        header_params['Accept'] = api_client.\
            select_header_accept(['application/json'])

        # HTTP header `Content-Type`
        header_params['Content-Type'] = api_client.\
            select_header_content_type(['multipart/form-data'])


        # Authentication setting
        auth_settings = []
        resource_path =  "v4.0/cells/report/generate/batch"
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
