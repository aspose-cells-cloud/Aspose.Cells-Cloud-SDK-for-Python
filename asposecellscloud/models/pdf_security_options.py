# coding: utf-8
"""
<copyright company="Aspose" file="PdfSecurityOptions.py">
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

from pprint import pformat


class PdfSecurityOptions(object):
    """
    Options for encrypting and access permissions for a PDF document.            PDF/A does not
    allow security setting.
    """

    swagger_types = {
        "annotations_permission": "bool",
        "assemble_document_permission": "bool",
        "extract_content_permission": "bool",
        "fill_forms_permission": "bool",
        "full_quality_print_permission": "bool",
        "modify_document_permission": "bool",
        "owner_password": "str",
        "print_permission": "bool",
        "user_password": "str",
    }

    attribute_map = {
        "annotations_permission": "AnnotationsPermission",
        "assemble_document_permission": "AssembleDocumentPermission",
        "extract_content_permission": "ExtractContentPermission",
        "fill_forms_permission": "FillFormsPermission",
        "full_quality_print_permission": "FullQualityPrintPermission",
        "modify_document_permission": "ModifyDocumentPermission",
        "owner_password": "OwnerPassword",
        "print_permission": "PrintPermission",
        "user_password": "UserPassword",
    }

    @staticmethod
    def get_swagger_types():
        return PdfSecurityOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return PdfSecurityOptions.attribute_map

    def __init__(
        self,
        annotations_permission=None,
        assemble_document_permission=None,
        extract_content_permission=None,
        fill_forms_permission=None,
        full_quality_print_permission=None,
        modify_document_permission=None,
        owner_password=None,
        print_permission=None,
        user_password=None,
        **kw
    ):
        """
        PdfSecurityOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["annotations_permission"] = None
        self.container["assemble_document_permission"] = None
        self.container["extract_content_permission"] = None
        self.container["fill_forms_permission"] = None
        self.container["full_quality_print_permission"] = None
        self.container["modify_document_permission"] = None
        self.container["owner_password"] = None
        self.container["print_permission"] = None
        self.container["user_password"] = None
        params = locals()
        self.annotations_permission = annotations_permission
        if "annotations_permission" in params:
            self.annotations_permission = params["annotations_permission"]

        self.assemble_document_permission = assemble_document_permission
        if "assemble_document_permission" in params:
            self.assemble_document_permission = params["assemble_document_permission"]

        self.extract_content_permission = extract_content_permission
        if "extract_content_permission" in params:
            self.extract_content_permission = params["extract_content_permission"]

        self.fill_forms_permission = fill_forms_permission
        if "fill_forms_permission" in params:
            self.fill_forms_permission = params["fill_forms_permission"]

        self.full_quality_print_permission = full_quality_print_permission
        if "full_quality_print_permission" in params:
            self.full_quality_print_permission = params["full_quality_print_permission"]

        self.modify_document_permission = modify_document_permission
        if "modify_document_permission" in params:
            self.modify_document_permission = params["modify_document_permission"]

        self.owner_password = owner_password
        if "owner_password" in params:
            self.owner_password = params["owner_password"]

        self.print_permission = print_permission
        if "print_permission" in params:
            self.print_permission = params["print_permission"]

        self.user_password = user_password
        if "user_password" in params:
            self.user_password = params["user_password"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
