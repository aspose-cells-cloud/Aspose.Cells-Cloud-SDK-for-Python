# coding: utf-8
"""
<copyright company="Aspose" file="GetWorksheetWithFormatRequest.py">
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

class GetWorksheetWithFormatRequest(object):

    def __init__(self, name=None, sheet_name=None):
        self.name = name
        self.sheet_name = sheet_name
        self.area = None
        self.folder = None
        self.format = None
        self.horizontal_resolution = None
        self.one_page_per_sheet = None
        self.page_index = None
        self.print_headings = None
        self.storage_name = None
        self.vertical_resolution = None
        self.expand_query_parameters = {}

    def set_area(self, value):
        self.area = value

    def set_folder(self, value):
        self.folder = value

    def set_format(self, value):
        self.format = value

    def set_horizontal_resolution(self, value):
        self.horizontal_resolution = value

    def set_one_page_per_sheet(self, value):
        self.one_page_per_sheet = value

    def set_page_index(self, value):
        self.page_index = value

    def set_print_headings(self, value):
        self.print_headings = value

    def set_storage_name(self, value):
        self.storage_name = value

    def set_vertical_resolution(self, value):
        self.vertical_resolution = value

    def set_expand_query_parameter(self, query_name, query_value):
        self.expand_query_parameters[query_name] = query_value

    def create_http_request(self, api_client):

        collection_formats = {}

        path_params = {}
        path_params['name'] = self.name
        path_params['sheetName'] = self.sheet_name
        query_params = []
        if self.format is not None:
            query_params.append(('format', api_client.sanitize_for_serialization(self.format)))
        if self.vertical_resolution is not None:
            query_params.append(('verticalResolution', api_client.sanitize_for_serialization(self.vertical_resolution)))
        if self.horizontal_resolution is not None:
            query_params.append(('horizontalResolution', api_client.sanitize_for_serialization(self.horizontal_resolution)))
        if self.area is not None:
            query_params.append(('area', api_client.sanitize_for_serialization(self.area)))
        if self.page_index is not None:
            query_params.append(('pageIndex', api_client.sanitize_for_serialization(self.page_index)))
        if self.one_page_per_sheet is not None:
            query_params.append(('onePagePerSheet', api_client.sanitize_for_serialization(self.one_page_per_sheet)))
        if self.print_headings is not None:
            query_params.append(('printHeadings', api_client.sanitize_for_serialization(self.print_headings)))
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
        resource_path =  "v3.0/cells/{name}/worksheets/{sheetName}"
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
