# coding: utf-8
"""
<copyright company="Aspose" file="RemoveCharactersByPosition.py">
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


class RemoveCharactersByPosition(object):
    """
    Specifies which characters to remove based on their position within the text.
    """

    swagger_types = {
        "the_first_n_characters": "int",
        "the_last_n_characters": "int",
        "all_characters_before_text": "str",
        "all_characters_after_text": "str",
    }

    attribute_map = {
        "the_first_n_characters": "TheFirstNCharacters",
        "the_last_n_characters": "TheLastNCharacters",
        "all_characters_before_text": "AllCharactersBeforeText",
        "all_characters_after_text": "AllCharactersAfterText",
    }

    @staticmethod
    def get_swagger_types():
        return RemoveCharactersByPosition.swagger_types

    @staticmethod
    def get_attribute_map():
        return RemoveCharactersByPosition.attribute_map

    def __init__(
        self,
        the_first_n_characters=None,
        the_last_n_characters=None,
        all_characters_before_text=None,
        all_characters_after_text=None,
        **kw
    ):
        """
        RemoveCharactersByPosition - a model defined in Swagger
        """
        self.container = {}
        self.container["the_first_n_characters"] = None
        self.container["the_last_n_characters"] = None
        self.container["all_characters_before_text"] = None
        self.container["all_characters_after_text"] = None
        params = locals()
        self.the_first_n_characters = the_first_n_characters
        if "the_first_n_characters" in params:
            self.the_first_n_characters = params["the_first_n_characters"]

        self.the_last_n_characters = the_last_n_characters
        if "the_last_n_characters" in params:
            self.the_last_n_characters = params["the_last_n_characters"]

        self.all_characters_before_text = all_characters_before_text
        if "all_characters_before_text" in params:
            self.all_characters_before_text = params["all_characters_before_text"]

        self.all_characters_after_text = all_characters_after_text
        if "all_characters_after_text" in params:
            self.all_characters_after_text = params["all_characters_after_text"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
