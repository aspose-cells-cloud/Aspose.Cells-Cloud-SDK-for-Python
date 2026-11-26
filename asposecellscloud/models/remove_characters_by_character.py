# coding: utf-8
"""
<copyright company="Aspose" file="RemoveCharactersByCharacter.py">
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


class RemoveCharactersByCharacter(object):
    """
    Class summary: The features include fast and reliable performance, high-quality camera with
    portrait mode, long-lasting battery life, and a durable water-resistant design.
    """

    swagger_types = {
        "remove_text_method": "str",
        "remove_characters": "list[str]",
        "remove_character_sets_type": "str",
    }

    attribute_map = {
        "remove_text_method": "RemoveTextMethod",
        "remove_characters": "RemoveCharacters",
        "remove_character_sets_type": "RemoveCharacterSetsType",
    }

    @staticmethod
    def get_swagger_types():
        return RemoveCharactersByCharacter.swagger_types

    @staticmethod
    def get_attribute_map():
        return RemoveCharactersByCharacter.attribute_map

    def __init__(
        self,
        remove_text_method=None,
        remove_characters=None,
        remove_character_sets_type=None,
        **kw
    ):
        """
        RemoveCharactersByCharacter - a model defined in Swagger
        """
        self.container = {}
        self.container["remove_text_method"] = None
        self.container["remove_characters"] = None
        self.container["remove_character_sets_type"] = None
        params = locals()
        self.remove_text_method = remove_text_method
        if "remove_text_method" in params:
            self.remove_text_method = params["remove_text_method"]

        self.remove_characters = remove_characters
        if "remove_characters" in params:
            self.remove_characters = params["remove_characters"]

        self.remove_character_sets_type = remove_character_sets_type
        if "remove_character_sets_type" in params:
            self.remove_character_sets_type = params["remove_character_sets_type"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
