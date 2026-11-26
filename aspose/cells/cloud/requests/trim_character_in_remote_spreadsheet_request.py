# coding: utf-8
"""
<copyright company="Aspose" file="TrimCharacterInRemoteSpreadsheetRequest.py">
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

class TrimCharacterInRemoteSpreadsheetRequest(object):

    def __init__(self, name=None, range=None, worksheet=None):
        self.name = name
        self.range = range
        self.worksheet = worksheet
        self.folder = None
        self.password = None
        self.region = None
        self.remove_all_line_breaks = None
        self.remove_extra_line_breaks = None
        self.storage_name = None
        self.trim_content = None
        self.trim_leading = None
        self.trim_non_breaking_spaces = None
        self.trim_space_between_word_to1 = None
        self.trim_trailing = None
        self.expand_query_parameters = {}

    def set_folder(self, value):
        self.folder = value

    def set_password(self, value):
        self.password = value

    def set_region(self, value):
        self.region = value

    def set_remove_all_line_breaks(self, value):
        self.remove_all_line_breaks = value

    def set_remove_extra_line_breaks(self, value):
        self.remove_extra_line_breaks = value

    def set_storage_name(self, value):
        self.storage_name = value

    def set_trim_content(self, value):
        self.trim_content = value

    def set_trim_leading(self, value):
        self.trim_leading = value

    def set_trim_non_breaking_spaces(self, value):
        self.trim_non_breaking_spaces = value

    def set_trim_space_between_word_to1(self, value):
        self.trim_space_between_word_to1 = value

    def set_trim_trailing(self, value):
        self.trim_trailing = value

    def set_expand_query_parameter(self, query_name, query_value):
        self.expand_query_parameters[query_name] = query_value

    def create_http_request(self, api_client):

        collection_formats = {}

        path_params = {}
        path_params['name'] = self.name
        path_params['worksheet'] = self.worksheet
        path_params['range'] = self.range
        query_params = []
        if self.trim_content is not None:
            query_params.append(('trimContent', api_client.sanitize_for_serialization(self.trim_content)))
        if self.trim_leading is not None:
            query_params.append(('trimLeading', api_client.sanitize_for_serialization(self.trim_leading)))
        if self.trim_trailing is not None:
            query_params.append(('trimTrailing', api_client.sanitize_for_serialization(self.trim_trailing)))
        if self.trim_space_between_word_to1 is not None:
            query_params.append(('trimSpaceBetweenWordTo1', api_client.sanitize_for_serialization(self.trim_space_between_word_to1)))
        if self.trim_non_breaking_spaces is not None:
            query_params.append(('trimNonBreakingSpaces', api_client.sanitize_for_serialization(self.trim_non_breaking_spaces)))
        if self.remove_extra_line_breaks is not None:
            query_params.append(('removeExtraLineBreaks', api_client.sanitize_for_serialization(self.remove_extra_line_breaks)))
        if self.remove_all_line_breaks is not None:
            query_params.append(('removeAllLineBreaks', api_client.sanitize_for_serialization(self.remove_all_line_breaks)))
        if self.folder is not None:
            query_params.append(('folder', api_client.sanitize_for_serialization(self.folder)))
        if self.storage_name is not None:
            query_params.append(('storageName', api_client.sanitize_for_serialization(self.storage_name)))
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
        resource_path =  "v4.0/cells/{name}/worksheets/{worksheet}/range/{range}/content/trim"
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
