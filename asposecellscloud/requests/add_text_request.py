# coding: utf-8
"""
<copyright company="Aspose" file="AddTextRequest.py">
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

class AddTextRequest(object):

    def __init__(self, position=None, spreadsheet=None, text=None):
        self.position = position
        self.spreadsheet = spreadsheet
        self.text = text
        self.out_path = None
        self.out_storage_name = None
        self.password = None
        self.range = None
        self.region = None
        self.select_text = None
        self.skip_empty_cells = None
        self.worksheet = None
        self.expand_query_parameters = {}

    def set_out_path(self, value):
        self.out_path = value

    def set_out_storage_name(self, value):
        self.out_storage_name = value

    def set_password(self, value):
        self.password = value

    def set_range(self, value):
        self.range = value

    def set_region(self, value):
        self.region = value

    def set_select_text(self, value):
        self.select_text = value

    def set_skip_empty_cells(self, value):
        self.skip_empty_cells = value

    def set_worksheet(self, value):
        self.worksheet = value

    def set_expand_query_parameter(self, query_name, query_value):
        self.expand_query_parameters[query_name] = query_value

    def create_http_request(self, api_client):

        collection_formats = {}

        path_params = {}
        query_params = []
        if self.text is not None:
            query_params.append(('text', api_client.sanitize_for_serialization(self.text)))
        if self.position is not None:
            query_params.append(('position', api_client.sanitize_for_serialization(self.position)))
        if self.select_text is not None:
            query_params.append(('selectText', api_client.sanitize_for_serialization(self.select_text)))
        if self.skip_empty_cells is not None:
            query_params.append(('skipEmptyCells', api_client.sanitize_for_serialization(self.skip_empty_cells)))
        if self.worksheet is not None:
            query_params.append(('worksheet', api_client.sanitize_for_serialization(self.worksheet)))
        if self.range is not None:
            query_params.append(('range', api_client.sanitize_for_serialization(self.range)))
        if self.out_path is not None:
            query_params.append(('outPath', api_client.sanitize_for_serialization(self.out_path)))
        if self.out_storage_name is not None:
            query_params.append(('outStorageName', api_client.sanitize_for_serialization(self.out_storage_name)))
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
        if self.spreadsheet:
            local_var_files['Spreadsheet'] = self.spreadsheet

        body_params = None
        # HTTP header `Accept`
        header_params['Accept'] = api_client.\
            select_header_accept(['application/json'])

        # HTTP header `Content-Type`
        header_params['Content-Type'] = api_client.\
            select_header_content_type(['multipart/form-data'])


        # Authentication setting
        auth_settings = []
        resource_path =  "v4.0/cells/content/add/text"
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
