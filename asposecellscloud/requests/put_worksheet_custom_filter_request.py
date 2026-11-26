# coding: utf-8
"""
<copyright company="Aspose" file="PutWorksheetCustomFilterRequest.py">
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

class PutWorksheetCustomFilterRequest(object):

    def __init__(self, criteria1=None, field_index=None, name=None, operator_type1=None, range=None, sheet_name=None):
        self.criteria1 = criteria1
        self.field_index = field_index
        self.name = name
        self.operator_type1 = operator_type1
        self.range = range
        self.sheet_name = sheet_name
        self.criteria2 = None
        self.folder = None
        self.is_and = None
        self.match_blanks = None
        self.operator_type2 = None
        self.refresh = None
        self.storage_name = None
        self.expand_query_parameters = {}

    def set_criteria2(self, value):
        self.criteria2 = value

    def set_folder(self, value):
        self.folder = value

    def set_is_and(self, value):
        self.is_and = value

    def set_match_blanks(self, value):
        self.match_blanks = value

    def set_operator_type2(self, value):
        self.operator_type2 = value

    def set_refresh(self, value):
        self.refresh = value

    def set_storage_name(self, value):
        self.storage_name = value

    def set_expand_query_parameter(self, query_name, query_value):
        self.expand_query_parameters[query_name] = query_value

    def create_http_request(self, api_client):

        collection_formats = {}

        path_params = {}
        path_params['name'] = self.name
        path_params['sheetName'] = self.sheet_name
        query_params = []
        if self.range is not None:
            query_params.append(('range', api_client.sanitize_for_serialization(self.range)))
        if self.field_index is not None:
            query_params.append(('fieldIndex', api_client.sanitize_for_serialization(self.field_index)))
        if self.operator_type1 is not None:
            query_params.append(('operatorType1', api_client.sanitize_for_serialization(self.operator_type1)))
        if self.criteria1 is not None:
            query_params.append(('criteria1', api_client.sanitize_for_serialization(self.criteria1)))
        if self.is_and is not None:
            query_params.append(('isAnd', api_client.sanitize_for_serialization(self.is_and)))
        if self.operator_type2 is not None:
            query_params.append(('operatorType2', api_client.sanitize_for_serialization(self.operator_type2)))
        if self.criteria2 is not None:
            query_params.append(('criteria2', api_client.sanitize_for_serialization(self.criteria2)))
        if self.match_blanks is not None:
            query_params.append(('matchBlanks', api_client.sanitize_for_serialization(self.match_blanks)))
        if self.refresh is not None:
            query_params.append(('refresh', api_client.sanitize_for_serialization(self.refresh)))
        if self.folder is not None:
            query_params.append(('folder', api_client.sanitize_for_serialization(self.folder)))
        if self.storage_name is not None:
            query_params.append(('storageName', api_client.sanitize_for_serialization(self.storage_name)))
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
        resource_path =  "v3.0/cells/{name}/worksheets/{sheetName}/autoFilter/custom"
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
