# coding: utf-8
"""
<copyright company="Aspose" file="PutWorksheetShapeRequest.py">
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

class PutWorksheetShapeRequest(object):

    def __init__(self, name=None, sheet_name=None):
        self.name = name
        self.sheet_name = sheet_name
        self.drawing_type = None
        self.folder = None
        self.height = None
        self.left = None
        self.shape_dto = None
        self.storage_name = None
        self.top = None
        self.upper_left_column = None
        self.upper_left_row = None
        self.width = None
        self.expand_query_parameters = {}

    def set_drawing_type(self, value):
        self.drawing_type = value

    def set_folder(self, value):
        self.folder = value

    def set_height(self, value):
        self.height = value

    def set_left(self, value):
        self.left = value

    def set_shape_dto(self, value):
        self.shape_dto = value

    def set_storage_name(self, value):
        self.storage_name = value

    def set_top(self, value):
        self.top = value

    def set_upper_left_column(self, value):
        self.upper_left_column = value

    def set_upper_left_row(self, value):
        self.upper_left_row = value

    def set_width(self, value):
        self.width = value

    def set_expand_query_parameter(self, query_name, query_value):
        self.expand_query_parameters[query_name] = query_value

    def create_http_request(self, api_client):

        collection_formats = {}

        path_params = {}
        path_params['name'] = self.name
        path_params['sheetName'] = self.sheet_name
        query_params = []
        if self.drawing_type is not None:
            query_params.append(('DrawingType', api_client.sanitize_for_serialization(self.drawing_type)))
        if self.upper_left_row is not None:
            query_params.append(('upperLeftRow', api_client.sanitize_for_serialization(self.upper_left_row)))
        if self.upper_left_column is not None:
            query_params.append(('upperLeftColumn', api_client.sanitize_for_serialization(self.upper_left_column)))
        if self.top is not None:
            query_params.append(('top', api_client.sanitize_for_serialization(self.top)))
        if self.left is not None:
            query_params.append(('left', api_client.sanitize_for_serialization(self.left)))
        if self.width is not None:
            query_params.append(('width', api_client.sanitize_for_serialization(self.width)))
        if self.height is not None:
            query_params.append(('height', api_client.sanitize_for_serialization(self.height)))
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
        body_params = self.shape_dto
        # HTTP header `Accept`
        header_params['Accept'] = api_client.\
            select_header_accept(['application/json'])

        # HTTP header `Content-Type`
        header_params['Content-Type'] = api_client.\
            select_header_content_type(['application/json'])


        # Authentication setting
        auth_settings = []
        resource_path =  "v3.0/cells/{name}/worksheets/{sheetName}/shapes"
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
