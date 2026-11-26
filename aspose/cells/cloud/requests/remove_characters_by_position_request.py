# coding: utf-8
"""
<copyright company="Aspose" file="RemoveCharactersByPositionRequest.py">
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

class RemoveCharactersByPositionRequest(object):

    def __init__(self, spreadsheet=None):
        self.spreadsheet = spreadsheet
        self.all_characters_after_text = None
        self.all_characters_before_text = None
        self.case_sensitive = None
        self.out_path = None
        self.out_storage_name = None
        self.password = None
        self.range = None
        self.region = None
        self.the_first_n_characters = None
        self.the_last_n_characters = None
        self.worksheet = None
        self.expand_query_parameters = {}

    def set_all_characters_after_text(self, value):
        self.all_characters_after_text = value

    def set_all_characters_before_text(self, value):
        self.all_characters_before_text = value

    def set_case_sensitive(self, value):
        self.case_sensitive = value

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

    def set_the_first_n_characters(self, value):
        self.the_first_n_characters = value

    def set_the_last_n_characters(self, value):
        self.the_last_n_characters = value

    def set_worksheet(self, value):
        self.worksheet = value

    def set_expand_query_parameter(self, query_name, query_value):
        self.expand_query_parameters[query_name] = query_value

    def create_http_request(self, api_client):

        collection_formats = {}

        path_params = {}
        query_params = []
        if self.the_first_n_characters is not None:
            query_params.append(('theFirstNCharacters', api_client.sanitize_for_serialization(self.the_first_n_characters)))
        if self.the_last_n_characters is not None:
            query_params.append(('theLastNCharacters', api_client.sanitize_for_serialization(self.the_last_n_characters)))
        if self.all_characters_before_text is not None:
            query_params.append(('allCharactersBeforeText', api_client.sanitize_for_serialization(self.all_characters_before_text)))
        if self.all_characters_after_text is not None:
            query_params.append(('allCharactersAfterText', api_client.sanitize_for_serialization(self.all_characters_after_text)))
        if self.case_sensitive is not None:
            query_params.append(('caseSensitive', api_client.sanitize_for_serialization(self.case_sensitive)))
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
        resource_path =  "v4.0/cells/content/remove/characters-by-position"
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
