# coding: utf-8
"""
<copyright company="Aspose" file="TranslateSpreadsheetRequest.py">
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

class TranslateSpreadsheetRequest(object):

    def __init__(self, spreadsheet=None, target_language=None):
        self.spreadsheet = spreadsheet
        self.target_language = target_language
        self.custom_api_key = None
        self.custom_endpoint = None
        self.custom_model = None
        self.password = None
        self.region = None
        self.expand_query_parameters = {}

    def set_custom_api_key(self, value):
        self.custom_api_key = value

    def set_custom_endpoint(self, value):
        self.custom_endpoint = value

    def set_custom_model(self, value):
        self.custom_model = value

    def set_password(self, value):
        self.password = value

    def set_region(self, value):
        self.region = value

    def set_expand_query_parameter(self, query_name, query_value):
        self.expand_query_parameters[query_name] = query_value

    def create_http_request(self, api_client):

        collection_formats = {}

        path_params = {}
        query_params = []
        if self.target_language is not None:
            query_params.append(('targetLanguage', api_client.sanitize_for_serialization(self.target_language)))
        if self.custom_endpoint is not None:
            query_params.append(('customEndpoint', api_client.sanitize_for_serialization(self.custom_endpoint)))
        if self.custom_api_key is not None:
            query_params.append(('customApiKey', api_client.sanitize_for_serialization(self.custom_api_key)))
        if self.custom_model is not None:
            query_params.append(('customModel', api_client.sanitize_for_serialization(self.custom_model)))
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
        resource_path =  "v4.0/cells/ai/translate/spreadsheet"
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
