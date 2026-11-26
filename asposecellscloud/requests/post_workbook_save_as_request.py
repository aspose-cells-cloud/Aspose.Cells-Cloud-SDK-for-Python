# coding: utf-8
"""
<copyright company="Aspose" file="PostWorkbookSaveAsRequest.py">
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

class PostWorkbookSaveAsRequest(object):

    def __init__(self, name=None, newfilename=None):
        self.name = name
        self.newfilename = newfilename
        self.check_excel_restriction = None
        self.folder = None
        self.fonts_location = None
        self.is_auto_fit_columns = None
        self.is_auto_fit_rows = None
        self.one_page_per_sheet = None
        self.out_storage_name = None
        self.page_tall_fit_on_per_sheet = None
        self.page_wide_fit_on_per_sheet = None
        self.region = None
        self.save_options = None
        self.storage_name = None
        self.expand_query_parameters = {}

    def set_check_excel_restriction(self, value):
        self.check_excel_restriction = value

    def set_folder(self, value):
        self.folder = value

    def set_fonts_location(self, value):
        self.fonts_location = value

    def set_is_auto_fit_columns(self, value):
        self.is_auto_fit_columns = value

    def set_is_auto_fit_rows(self, value):
        self.is_auto_fit_rows = value

    def set_one_page_per_sheet(self, value):
        self.one_page_per_sheet = value

    def set_out_storage_name(self, value):
        self.out_storage_name = value

    def set_page_tall_fit_on_per_sheet(self, value):
        self.page_tall_fit_on_per_sheet = value

    def set_page_wide_fit_on_per_sheet(self, value):
        self.page_wide_fit_on_per_sheet = value

    def set_region(self, value):
        self.region = value

    def set_save_options(self, value):
        self.save_options = value

    def set_storage_name(self, value):
        self.storage_name = value

    def set_expand_query_parameter(self, query_name, query_value):
        self.expand_query_parameters[query_name] = query_value

    def create_http_request(self, api_client):

        collection_formats = {}

        path_params = {}
        path_params['name'] = self.name
        query_params = []
        if self.newfilename is not None:
            query_params.append(('newfilename', api_client.sanitize_for_serialization(self.newfilename)))
        if self.is_auto_fit_rows is not None:
            query_params.append(('isAutoFitRows', api_client.sanitize_for_serialization(self.is_auto_fit_rows)))
        if self.is_auto_fit_columns is not None:
            query_params.append(('isAutoFitColumns', api_client.sanitize_for_serialization(self.is_auto_fit_columns)))
        if self.folder is not None:
            query_params.append(('folder', api_client.sanitize_for_serialization(self.folder)))
        if self.storage_name is not None:
            query_params.append(('storageName', api_client.sanitize_for_serialization(self.storage_name)))
        if self.out_storage_name is not None:
            query_params.append(('outStorageName', api_client.sanitize_for_serialization(self.out_storage_name)))
        if self.check_excel_restriction is not None:
            query_params.append(('checkExcelRestriction', api_client.sanitize_for_serialization(self.check_excel_restriction)))
        if self.region is not None:
            query_params.append(('region', api_client.sanitize_for_serialization(self.region)))
        if self.page_wide_fit_on_per_sheet is not None:
            query_params.append(('pageWideFitOnPerSheet', api_client.sanitize_for_serialization(self.page_wide_fit_on_per_sheet)))
        if self.page_tall_fit_on_per_sheet is not None:
            query_params.append(('pageTallFitOnPerSheet', api_client.sanitize_for_serialization(self.page_tall_fit_on_per_sheet)))
        if self.one_page_per_sheet is not None:
            query_params.append(('onePagePerSheet', api_client.sanitize_for_serialization(self.one_page_per_sheet)))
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

        body_params = None
        body_params = self.save_options
        # HTTP header `Accept`
        header_params['Accept'] = api_client.\
            select_header_accept(['application/json'])

        # HTTP header `Content-Type`
        header_params['Content-Type'] = api_client.\
            select_header_content_type(['application/json'])


        # Authentication setting
        auth_settings = []
        resource_path =  "v3.0/cells/{name}/SaveAs"
        # path parameters
        if path_params:
            path_params = api_client.sanitize_for_serialization(path_params)
            path_params = api_client.parameters_to_tuples(path_params, collection_formats)
            for k, v in path_params:
                # specified safe chars, encode everything
                resource_path = resource_path.replace('{%s}' % k, quote(str(v), safe='/'))
        return {
                "method": "POST",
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
