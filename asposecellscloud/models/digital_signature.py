# coding: utf-8
"""
<copyright company="Aspose" file="DigitalSignature.py">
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


class DigitalSignature(object):
    """
    Signature in file.
    """

    swagger_types = {
        "comments": "str",
        "sign_time": "str",
        "id": "str",
        "password": "str",
        "image": "list[int]",
        "provider_id": "str",
        "is_valid": "bool",
        "x_ad_es_type": "str",
    }

    attribute_map = {
        "comments": "Comments",
        "sign_time": "SignTime",
        "id": "Id",
        "password": "Password",
        "image": "Image",
        "provider_id": "ProviderId",
        "is_valid": "IsValid",
        "x_ad_es_type": "XAdESType",
    }

    @staticmethod
    def get_swagger_types():
        return DigitalSignature.swagger_types

    @staticmethod
    def get_attribute_map():
        return DigitalSignature.attribute_map

    def __init__(
        self,
        comments=None,
        sign_time=None,
        id=None,
        password=None,
        image=None,
        provider_id=None,
        is_valid=None,
        x_ad_es_type=None,
        **kw
    ):
        """
        DigitalSignature - a model defined in Swagger
        """
        self.container = {}
        self.container["comments"] = None
        self.container["sign_time"] = None
        self.container["id"] = None
        self.container["password"] = None
        self.container["image"] = None
        self.container["provider_id"] = None
        self.container["is_valid"] = None
        self.container["x_ad_es_type"] = None
        params = locals()
        self.comments = comments
        if "comments" in params:
            self.comments = params["comments"]

        self.sign_time = sign_time
        if "sign_time" in params:
            self.sign_time = params["sign_time"]

        self.id = id
        if "id" in params:
            self.id = params["id"]

        self.password = password
        if "password" in params:
            self.password = params["password"]

        self.image = image
        if "image" in params:
            self.image = params["image"]

        self.provider_id = provider_id
        if "provider_id" in params:
            self.provider_id = params["provider_id"]

        self.is_valid = is_valid
        if "is_valid" in params:
            self.is_valid = params["is_valid"]

        self.x_ad_es_type = x_ad_es_type
        if "x_ad_es_type" in params:
            self.x_ad_es_type = params["x_ad_es_type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
