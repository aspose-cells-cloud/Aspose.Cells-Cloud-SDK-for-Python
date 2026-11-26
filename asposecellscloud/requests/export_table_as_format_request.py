# coding: utf-8
"""
<copyright company="Aspose" file="ExportTableAsFormatRequest.py">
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

class ExportTableAsFormatRequest(object):

    def __init__(self, format=None, name=None, table_name=None, worksheet=None):
        self.format = format
        self.name = name
        self.table_name = table_name
        self.worksheet = worksheet
        self.auto_columns_fit = None
        self.auto_rows_fit = None
        self.folder = None
        self.fonts_location = None
        self.out_path = None
        self.out_storage_name = None
        self.password = None
        self.region = None
        self.storage_name = None
        self.expand_query_parameters = {}

    def set_auto_columns_fit(self, value):
        self.auto_columns_fit = value

    def set_auto_rows_fit(self, value):
        self.auto_rows_fit = value

    def set_folder(self, value):
        self.folder = value

    def set_fonts_location(self, value):
        self.fonts_location = value

    def set_out_path(self, value):
        self.out_path = value

    def set_out_storage_name(self, value):
        self.out_storage_name = value

    def set_password(self, value):
        self.password = value

    def set_region(self, value):
        self.region = value

    def set_storage_name(self, value):
        self.storage_name = value

    def set_expand_query_parameter(self, query_name, query_value):
        self.expand_query_parameters[query_name] = query_value

    def create_http_request(self, api_client):

        collection_formats = {}

        path_params = {}
        path_params['name'] = self.name
        path_params['worksheet'] = self.worksheet
        path_params['tableName'] = self.table_name
        query_params = []
        if self.format is not None:
            query_params.append(('format', api_client.sanitize_for_serialization(self.format)))
        if self.folder is not None:
            query_params.append(('folder', api_client.sanitize_for_serialization(self.folder)))
        if self.storage_name is not None:
            query_params.append(('storageName', api_client.sanitize_for_serialization(self.storage_name)))
        if self.out_path is not None:
            query_params.append(('outPath', api_client.sanitize_for_serialization(self.out_path)))
        if self.out_storage_name is not None:
            query_params.append(('outStorageName', api_client.sanitize_for_serialization(self.out_storage_name)))
        if self.fonts_location is not None:
            query_params.append(('fontsLocation', api_client.sanitize_for_serialization(self.fonts_location)))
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

        body_params = None
        # HTTP header `Accept`
        header_params['Accept'] = api_client.\
            select_header_accept(['application/json'])

        # HTTP header `Content-Type`
        header_params['Content-Type'] = api_client.\
            select_header_content_type(['application/json'])


        # Authentication setting
        auth_settings = []
        resource_path =  "v4.0/cells/{name}/worksheets/{worksheet}/tables/{tableName}"
        # path parameters
        if path_params:
            path_params = api_client.sanitize_for_serialization(path_params)
            path_params = api_client.parameters_to_tuples(path_params, collection_formats)
            for k, v in path_params:
                # specified safe chars, encode everything
                resource_path = resource_path.replace('{%s}' % k, quote(str(v), safe='/'))
        return {
                "method": "GET",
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
