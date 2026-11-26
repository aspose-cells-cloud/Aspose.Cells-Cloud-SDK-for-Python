# coding: utf-8
"""
<copyright company="Aspose" file="Worksheet.py">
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


class Worksheet(object):
    """
    Encapsulates the object that represents a single worksheet.
    """

    swagger_types = {
        "links": "list[Link]",
        "display_right_to_left": "bool",
        "display_zeros": "bool",
        "first_visible_column": "int",
        "first_visible_row": "int",
        "name": "str",
        "index": "int",
        "is_gridlines_visible": "bool",
        "is_outline_shown": "bool",
        "is_page_break_preview": "bool",
        "is_visible": "bool",
        "is_protected": "bool",
        "is_row_column_headers_visible": "bool",
        "is_ruler_visible": "bool",
        "is_selected": "bool",
        "tab_color": "Color",
        "transition_entry": "bool",
        "transition_evaluation": "bool",
        "type": "str",
        "view_type": "str",
        "visibility_type": "str",
        "zoom": "int",
        "cells": "LinkElement",
        "charts": "LinkElement",
        "auto_shapes": "LinkElement",
        "ole_objects": "LinkElement",
        "comments": "LinkElement",
        "pictures": "LinkElement",
        "merged_cells": "LinkElement",
        "validations": "LinkElement",
        "conditional_formattings": "LinkElement",
        "hyperlinks": "LinkElement",
    }

    attribute_map = {
        "links": "Links",
        "display_right_to_left": "DisplayRightToLeft",
        "display_zeros": "DisplayZeros",
        "first_visible_column": "FirstVisibleColumn",
        "first_visible_row": "FirstVisibleRow",
        "name": "Name",
        "index": "Index",
        "is_gridlines_visible": "IsGridlinesVisible",
        "is_outline_shown": "IsOutlineShown",
        "is_page_break_preview": "IsPageBreakPreview",
        "is_visible": "IsVisible",
        "is_protected": "IsProtected",
        "is_row_column_headers_visible": "IsRowColumnHeadersVisible",
        "is_ruler_visible": "IsRulerVisible",
        "is_selected": "IsSelected",
        "tab_color": "TabColor",
        "transition_entry": "TransitionEntry",
        "transition_evaluation": "TransitionEvaluation",
        "type": "Type",
        "view_type": "ViewType",
        "visibility_type": "VisibilityType",
        "zoom": "Zoom",
        "cells": "Cells",
        "charts": "Charts",
        "auto_shapes": "AutoShapes",
        "ole_objects": "OleObjects",
        "comments": "Comments",
        "pictures": "Pictures",
        "merged_cells": "MergedCells",
        "validations": "Validations",
        "conditional_formattings": "ConditionalFormattings",
        "hyperlinks": "Hyperlinks",
    }

    @staticmethod
    def get_swagger_types():
        return Worksheet.swagger_types

    @staticmethod
    def get_attribute_map():
        return Worksheet.attribute_map

    def __init__(
        self,
        links=None,
        display_right_to_left=None,
        display_zeros=None,
        first_visible_column=None,
        first_visible_row=None,
        name=None,
        index=None,
        is_gridlines_visible=None,
        is_outline_shown=None,
        is_page_break_preview=None,
        is_visible=None,
        is_protected=None,
        is_row_column_headers_visible=None,
        is_ruler_visible=None,
        is_selected=None,
        tab_color=None,
        transition_entry=None,
        transition_evaluation=None,
        type=None,
        view_type=None,
        visibility_type=None,
        zoom=None,
        cells=None,
        charts=None,
        auto_shapes=None,
        ole_objects=None,
        comments=None,
        pictures=None,
        merged_cells=None,
        validations=None,
        conditional_formattings=None,
        hyperlinks=None,
        **kw
    ):
        """
        Worksheet - a model defined in Swagger
        """
        self.container = {}
        self.container["links"] = None
        self.container["display_right_to_left"] = None
        self.container["display_zeros"] = None
        self.container["first_visible_column"] = None
        self.container["first_visible_row"] = None
        self.container["name"] = None
        self.container["index"] = None
        self.container["is_gridlines_visible"] = None
        self.container["is_outline_shown"] = None
        self.container["is_page_break_preview"] = None
        self.container["is_visible"] = None
        self.container["is_protected"] = None
        self.container["is_row_column_headers_visible"] = None
        self.container["is_ruler_visible"] = None
        self.container["is_selected"] = None
        self.container["tab_color"] = None
        self.container["transition_entry"] = None
        self.container["transition_evaluation"] = None
        self.container["type"] = None
        self.container["view_type"] = None
        self.container["visibility_type"] = None
        self.container["zoom"] = None
        self.container["cells"] = None
        self.container["charts"] = None
        self.container["auto_shapes"] = None
        self.container["ole_objects"] = None
        self.container["comments"] = None
        self.container["pictures"] = None
        self.container["merged_cells"] = None
        self.container["validations"] = None
        self.container["conditional_formattings"] = None
        self.container["hyperlinks"] = None
        params = locals()
        self.links = links
        if "links" in params:
            self.links = params["links"]

        self.display_right_to_left = display_right_to_left
        if "display_right_to_left" in params:
            self.display_right_to_left = params["display_right_to_left"]

        self.display_zeros = display_zeros
        if "display_zeros" in params:
            self.display_zeros = params["display_zeros"]

        self.first_visible_column = first_visible_column
        if "first_visible_column" in params:
            self.first_visible_column = params["first_visible_column"]

        self.first_visible_row = first_visible_row
        if "first_visible_row" in params:
            self.first_visible_row = params["first_visible_row"]

        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.index = index
        if "index" in params:
            self.index = params["index"]

        self.is_gridlines_visible = is_gridlines_visible
        if "is_gridlines_visible" in params:
            self.is_gridlines_visible = params["is_gridlines_visible"]

        self.is_outline_shown = is_outline_shown
        if "is_outline_shown" in params:
            self.is_outline_shown = params["is_outline_shown"]

        self.is_page_break_preview = is_page_break_preview
        if "is_page_break_preview" in params:
            self.is_page_break_preview = params["is_page_break_preview"]

        self.is_visible = is_visible
        if "is_visible" in params:
            self.is_visible = params["is_visible"]

        self.is_protected = is_protected
        if "is_protected" in params:
            self.is_protected = params["is_protected"]

        self.is_row_column_headers_visible = is_row_column_headers_visible
        if "is_row_column_headers_visible" in params:
            self.is_row_column_headers_visible = params["is_row_column_headers_visible"]

        self.is_ruler_visible = is_ruler_visible
        if "is_ruler_visible" in params:
            self.is_ruler_visible = params["is_ruler_visible"]

        self.is_selected = is_selected
        if "is_selected" in params:
            self.is_selected = params["is_selected"]

        self.tab_color = tab_color
        if "tab_color" in params:
            self.tab_color = params["tab_color"]

        self.transition_entry = transition_entry
        if "transition_entry" in params:
            self.transition_entry = params["transition_entry"]

        self.transition_evaluation = transition_evaluation
        if "transition_evaluation" in params:
            self.transition_evaluation = params["transition_evaluation"]

        self.type = type
        if "type" in params:
            self.type = params["type"]

        self.view_type = view_type
        if "view_type" in params:
            self.view_type = params["view_type"]

        self.visibility_type = visibility_type
        if "visibility_type" in params:
            self.visibility_type = params["visibility_type"]

        self.zoom = zoom
        if "zoom" in params:
            self.zoom = params["zoom"]

        self.cells = cells
        if "cells" in params:
            self.cells = params["cells"]

        self.charts = charts
        if "charts" in params:
            self.charts = params["charts"]

        self.auto_shapes = auto_shapes
        if "auto_shapes" in params:
            self.auto_shapes = params["auto_shapes"]

        self.ole_objects = ole_objects
        if "ole_objects" in params:
            self.ole_objects = params["ole_objects"]

        self.comments = comments
        if "comments" in params:
            self.comments = params["comments"]

        self.pictures = pictures
        if "pictures" in params:
            self.pictures = params["pictures"]

        self.merged_cells = merged_cells
        if "merged_cells" in params:
            self.merged_cells = params["merged_cells"]

        self.validations = validations
        if "validations" in params:
            self.validations = params["validations"]

        self.conditional_formattings = conditional_formattings
        if "conditional_formattings" in params:
            self.conditional_formattings = params["conditional_formattings"]

        self.hyperlinks = hyperlinks
        if "hyperlinks" in params:
            self.hyperlinks = params["hyperlinks"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
