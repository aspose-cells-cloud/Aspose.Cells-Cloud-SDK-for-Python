# coding: utf-8
"""
<copyright company="Aspose" file="PutWorksheetChartRequest.py">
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

class PutWorksheetChartRequest(object):

    def __init__(self, chart_type=None, name=None, sheet_name=None):
        self.chart_type = chart_type
        self.name = name
        self.sheet_name = sheet_name
        self.area = None
        self.category_data = None
        self.data_labels = None
        self.data_labels_position = None
        self.folder = None
        self.is_auto_get_serial_name = None
        self.is_vertical = None
        self.lower_right_column = None
        self.lower_right_row = None
        self.pivot_table_name = None
        self.pivot_table_sheet = None
        self.storage_name = None
        self.title = None
        self.upper_left_column = None
        self.upper_left_row = None
        self.expand_query_parameters = {}

    def set_area(self, value):
        self.area = value

    def set_category_data(self, value):
        self.category_data = value

    def set_data_labels(self, value):
        self.data_labels = value

    def set_data_labels_position(self, value):
        self.data_labels_position = value

    def set_folder(self, value):
        self.folder = value

    def set_is_auto_get_serial_name(self, value):
        self.is_auto_get_serial_name = value

    def set_is_vertical(self, value):
        self.is_vertical = value

    def set_lower_right_column(self, value):
        self.lower_right_column = value

    def set_lower_right_row(self, value):
        self.lower_right_row = value

    def set_pivot_table_name(self, value):
        self.pivot_table_name = value

    def set_pivot_table_sheet(self, value):
        self.pivot_table_sheet = value

    def set_storage_name(self, value):
        self.storage_name = value

    def set_title(self, value):
        self.title = value

    def set_upper_left_column(self, value):
        self.upper_left_column = value

    def set_upper_left_row(self, value):
        self.upper_left_row = value

    def set_expand_query_parameter(self, query_name, query_value):
        self.expand_query_parameters[query_name] = query_value

    def create_http_request(self, api_client):

        collection_formats = {}

        path_params = {}
        path_params['name'] = self.name
        path_params['sheetName'] = self.sheet_name
        query_params = []
        if self.chart_type is not None:
            query_params.append(('chartType', api_client.sanitize_for_serialization(self.chart_type)))
        if self.upper_left_row is not None:
            query_params.append(('upperLeftRow', api_client.sanitize_for_serialization(self.upper_left_row)))
        if self.upper_left_column is not None:
            query_params.append(('upperLeftColumn', api_client.sanitize_for_serialization(self.upper_left_column)))
        if self.lower_right_row is not None:
            query_params.append(('lowerRightRow', api_client.sanitize_for_serialization(self.lower_right_row)))
        if self.lower_right_column is not None:
            query_params.append(('lowerRightColumn', api_client.sanitize_for_serialization(self.lower_right_column)))
        if self.area is not None:
            query_params.append(('area', api_client.sanitize_for_serialization(self.area)))
        if self.is_vertical is not None:
            query_params.append(('isVertical', api_client.sanitize_for_serialization(self.is_vertical)))
        if self.category_data is not None:
            query_params.append(('categoryData', api_client.sanitize_for_serialization(self.category_data)))
        if self.is_auto_get_serial_name is not None:
            query_params.append(('isAutoGetSerialName', api_client.sanitize_for_serialization(self.is_auto_get_serial_name)))
        if self.title is not None:
            query_params.append(('title', api_client.sanitize_for_serialization(self.title)))
        if self.folder is not None:
            query_params.append(('folder', api_client.sanitize_for_serialization(self.folder)))
        if self.data_labels is not None:
            query_params.append(('dataLabels', api_client.sanitize_for_serialization(self.data_labels)))
        if self.data_labels_position is not None:
            query_params.append(('dataLabelsPosition', api_client.sanitize_for_serialization(self.data_labels_position)))
        if self.pivot_table_sheet is not None:
            query_params.append(('pivotTableSheet', api_client.sanitize_for_serialization(self.pivot_table_sheet)))
        if self.pivot_table_name is not None:
            query_params.append(('pivotTableName', api_client.sanitize_for_serialization(self.pivot_table_name)))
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
        resource_path =  "v3.0/cells/{name}/worksheets/{sheetName}/charts"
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
