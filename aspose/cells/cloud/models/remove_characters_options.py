# coding: utf-8
"""
<copyright company="Aspose" file="RemoveCharactersOptions.py">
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
from .base_operate_options import BaseOperateOptions


class RemoveCharactersOptions(BaseOperateOptions):
    """
    Class summary: The class features discussing effective communication strategies, developing
    problem-solving skills, and increasing self-awareness for personal growth.
    """

    swagger_types = {
        "name": "str",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "scope_options": "ScopeOptions",
        "remove_characters_by_character": "RemoveCharactersByCharacter",
        "remove_characters_by_position": "RemoveCharactersByPosition",
    }

    attribute_map = {
        "name": "Name",
        "data_source": "DataSource",
        "file_info": "FileInfo",
        "scope_options": "ScopeOptions",
        "remove_characters_by_character": "RemoveCharactersByCharacter",
        "remove_characters_by_position": "RemoveCharactersByPosition",
    }

    @staticmethod
    def get_swagger_types():
        return RemoveCharactersOptions.swagger_types

    @staticmethod
    def get_attribute_map():
        return RemoveCharactersOptions.attribute_map

    def __init__(
        self,
        name=None,
        data_source=None,
        file_info=None,
        scope_options=None,
        remove_characters_by_character=None,
        remove_characters_by_position=None,
        **kw
    ):
        """
        RemoveCharactersOptions - a model defined in Swagger
        """
        self.container = {}
        self.container["name"] = None
        self.container["data_source"] = None
        self.container["file_info"] = None
        self.container["scope_options"] = None
        self.container["remove_characters_by_character"] = None
        self.container["remove_characters_by_position"] = None
        params = locals()
        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.data_source = data_source
        if "data_source" in params:
            self.data_source = params["data_source"]

        self.file_info = file_info
        if "file_info" in params:
            self.file_info = params["file_info"]

        self.scope_options = scope_options
        if "scope_options" in params:
            self.scope_options = params["scope_options"]

        self.remove_characters_by_character = remove_characters_by_character
        if "remove_characters_by_character" in params:
            self.remove_characters_by_character = params[
                "remove_characters_by_character"
            ]

        self.remove_characters_by_position = remove_characters_by_position
        if "remove_characters_by_position" in params:
            self.remove_characters_by_position = params["remove_characters_by_position"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
