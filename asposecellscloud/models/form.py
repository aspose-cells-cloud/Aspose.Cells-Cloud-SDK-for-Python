# coding: utf-8
"""
<copyright company="Aspose" file="Form.py">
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
from .shape import Shape


class Form(Shape):
    """
    I'm happy to help! Please provide the features you would like me to summarize into one
    sentence for the class.
    """

    swagger_types = {
        "form_type": "str",
        "checked_value": "str",
        "shadow": "bool",
        "input_range": "str",
        "selected_index": "int",
        "selected_value": "str",
        "selected_cell": "LinkElement",
        "drop_down_lines": "int",
        "item_count": "int",
        "selected_cells": "list[LinkElement]",
        "selection_type": "str",
        "is_checked": "bool",
        "current_value": "int",
        "min": "int",
        "max": "int",
        "incremental_change": "int",
        "page_change": "int",
        "is_horizontal": "bool",
        "name": "str",
        "mso_drawing_type": "str",
        "auto_shape_type": "str",
        "placement": "str",
        "upper_left_row": "int",
        "top": "int",
        "upper_left_column": "int",
        "left": "int",
        "lower_right_row": "int",
        "bottom": "int",
        "lower_right_column": "int",
        "right": "int",
        "width": "int",
        "height": "int",
        "x": "int",
        "y": "int",
        "rotation_angle": "float",
        "html_text": "str",
        "text": "str",
        "alternative_text": "str",
        "text_horizontal_alignment": "str",
        "text_horizontal_overflow": "str",
        "text_orientation_type": "str",
        "text_vertical_alignment": "str",
        "text_vertical_overflow": "str",
        "is_group": "bool",
        "is_hidden": "bool",
        "is_lock_aspect_ratio": "bool",
        "is_locked": "bool",
        "is_printable": "bool",
        "is_text_wrapped": "bool",
        "is_word_art": "bool",
        "linked_cell": "str",
        "z_order_position": "int",
        "font": "Font",
        "hyperlink": "str",
        "link": "Link",
    }

    attribute_map = {
        "form_type": "FormType",
        "checked_value": "CheckedValue",
        "shadow": "Shadow",
        "input_range": "InputRange",
        "selected_index": "SelectedIndex",
        "selected_value": "SelectedValue",
        "selected_cell": "SelectedCell",
        "drop_down_lines": "DropDownLines",
        "item_count": "ItemCount",
        "selected_cells": "SelectedCells",
        "selection_type": "SelectionType",
        "is_checked": "IsChecked",
        "current_value": "CurrentValue",
        "min": "Min",
        "max": "Max",
        "incremental_change": "IncrementalChange",
        "page_change": "PageChange",
        "is_horizontal": "IsHorizontal",
        "name": "Name",
        "mso_drawing_type": "MsoDrawingType",
        "auto_shape_type": "AutoShapeType",
        "placement": "Placement",
        "upper_left_row": "UpperLeftRow",
        "top": "Top",
        "upper_left_column": "UpperLeftColumn",
        "left": "Left",
        "lower_right_row": "LowerRightRow",
        "bottom": "Bottom",
        "lower_right_column": "LowerRightColumn",
        "right": "Right",
        "width": "Width",
        "height": "Height",
        "x": "X",
        "y": "Y",
        "rotation_angle": "RotationAngle",
        "html_text": "HtmlText",
        "text": "Text",
        "alternative_text": "AlternativeText",
        "text_horizontal_alignment": "TextHorizontalAlignment",
        "text_horizontal_overflow": "TextHorizontalOverflow",
        "text_orientation_type": "TextOrientationType",
        "text_vertical_alignment": "TextVerticalAlignment",
        "text_vertical_overflow": "TextVerticalOverflow",
        "is_group": "IsGroup",
        "is_hidden": "IsHidden",
        "is_lock_aspect_ratio": "IsLockAspectRatio",
        "is_locked": "IsLocked",
        "is_printable": "IsPrintable",
        "is_text_wrapped": "IsTextWrapped",
        "is_word_art": "IsWordArt",
        "linked_cell": "LinkedCell",
        "z_order_position": "ZOrderPosition",
        "font": "Font",
        "hyperlink": "Hyperlink",
        "link": "link",
    }

    @staticmethod
    def get_swagger_types():
        return Form.swagger_types

    @staticmethod
    def get_attribute_map():
        return Form.attribute_map

    def __init__(
        self,
        form_type=None,
        checked_value=None,
        shadow=None,
        input_range=None,
        selected_index=None,
        selected_value=None,
        selected_cell=None,
        drop_down_lines=None,
        item_count=None,
        selected_cells=None,
        selection_type=None,
        is_checked=None,
        current_value=None,
        min=None,
        max=None,
        incremental_change=None,
        page_change=None,
        is_horizontal=None,
        name=None,
        mso_drawing_type=None,
        auto_shape_type=None,
        placement=None,
        upper_left_row=None,
        top=None,
        upper_left_column=None,
        left=None,
        lower_right_row=None,
        bottom=None,
        lower_right_column=None,
        right=None,
        width=None,
        height=None,
        x=None,
        y=None,
        rotation_angle=None,
        html_text=None,
        text=None,
        alternative_text=None,
        text_horizontal_alignment=None,
        text_horizontal_overflow=None,
        text_orientation_type=None,
        text_vertical_alignment=None,
        text_vertical_overflow=None,
        is_group=None,
        is_hidden=None,
        is_lock_aspect_ratio=None,
        is_locked=None,
        is_printable=None,
        is_text_wrapped=None,
        is_word_art=None,
        linked_cell=None,
        z_order_position=None,
        font=None,
        hyperlink=None,
        link=None,
        **kw
    ):
        """
        Form - a model defined in Swagger
        """
        self.container = {}
        self.container["form_type"] = None
        self.container["checked_value"] = None
        self.container["shadow"] = None
        self.container["input_range"] = None
        self.container["selected_index"] = None
        self.container["selected_value"] = None
        self.container["selected_cell"] = None
        self.container["drop_down_lines"] = None
        self.container["item_count"] = None
        self.container["selected_cells"] = None
        self.container["selection_type"] = None
        self.container["is_checked"] = None
        self.container["current_value"] = None
        self.container["min"] = None
        self.container["max"] = None
        self.container["incremental_change"] = None
        self.container["page_change"] = None
        self.container["is_horizontal"] = None
        self.container["name"] = None
        self.container["mso_drawing_type"] = None
        self.container["auto_shape_type"] = None
        self.container["placement"] = None
        self.container["upper_left_row"] = None
        self.container["top"] = None
        self.container["upper_left_column"] = None
        self.container["left"] = None
        self.container["lower_right_row"] = None
        self.container["bottom"] = None
        self.container["lower_right_column"] = None
        self.container["right"] = None
        self.container["width"] = None
        self.container["height"] = None
        self.container["x"] = None
        self.container["y"] = None
        self.container["rotation_angle"] = None
        self.container["html_text"] = None
        self.container["text"] = None
        self.container["alternative_text"] = None
        self.container["text_horizontal_alignment"] = None
        self.container["text_horizontal_overflow"] = None
        self.container["text_orientation_type"] = None
        self.container["text_vertical_alignment"] = None
        self.container["text_vertical_overflow"] = None
        self.container["is_group"] = None
        self.container["is_hidden"] = None
        self.container["is_lock_aspect_ratio"] = None
        self.container["is_locked"] = None
        self.container["is_printable"] = None
        self.container["is_text_wrapped"] = None
        self.container["is_word_art"] = None
        self.container["linked_cell"] = None
        self.container["z_order_position"] = None
        self.container["font"] = None
        self.container["hyperlink"] = None
        self.container["link"] = None
        params = locals()
        self.form_type = form_type
        if "form_type" in params:
            self.form_type = params["form_type"]

        self.checked_value = checked_value
        if "checked_value" in params:
            self.checked_value = params["checked_value"]

        self.shadow = shadow
        if "shadow" in params:
            self.shadow = params["shadow"]

        self.input_range = input_range
        if "input_range" in params:
            self.input_range = params["input_range"]

        self.selected_index = selected_index
        if "selected_index" in params:
            self.selected_index = params["selected_index"]

        self.selected_value = selected_value
        if "selected_value" in params:
            self.selected_value = params["selected_value"]

        self.selected_cell = selected_cell
        if "selected_cell" in params:
            self.selected_cell = params["selected_cell"]

        self.drop_down_lines = drop_down_lines
        if "drop_down_lines" in params:
            self.drop_down_lines = params["drop_down_lines"]

        self.item_count = item_count
        if "item_count" in params:
            self.item_count = params["item_count"]

        self.selected_cells = selected_cells
        if "selected_cells" in params:
            self.selected_cells = params["selected_cells"]

        self.selection_type = selection_type
        if "selection_type" in params:
            self.selection_type = params["selection_type"]

        self.is_checked = is_checked
        if "is_checked" in params:
            self.is_checked = params["is_checked"]

        self.current_value = current_value
        if "current_value" in params:
            self.current_value = params["current_value"]

        self.min = min
        if "min" in params:
            self.min = params["min"]

        self.max = max
        if "max" in params:
            self.max = params["max"]

        self.incremental_change = incremental_change
        if "incremental_change" in params:
            self.incremental_change = params["incremental_change"]

        self.page_change = page_change
        if "page_change" in params:
            self.page_change = params["page_change"]

        self.is_horizontal = is_horizontal
        if "is_horizontal" in params:
            self.is_horizontal = params["is_horizontal"]

        self.name = name
        if "name" in params:
            self.name = params["name"]

        self.mso_drawing_type = mso_drawing_type
        if "mso_drawing_type" in params:
            self.mso_drawing_type = params["mso_drawing_type"]

        self.auto_shape_type = auto_shape_type
        if "auto_shape_type" in params:
            self.auto_shape_type = params["auto_shape_type"]

        self.placement = placement
        if "placement" in params:
            self.placement = params["placement"]

        self.upper_left_row = upper_left_row
        if "upper_left_row" in params:
            self.upper_left_row = params["upper_left_row"]

        self.top = top
        if "top" in params:
            self.top = params["top"]

        self.upper_left_column = upper_left_column
        if "upper_left_column" in params:
            self.upper_left_column = params["upper_left_column"]

        self.left = left
        if "left" in params:
            self.left = params["left"]

        self.lower_right_row = lower_right_row
        if "lower_right_row" in params:
            self.lower_right_row = params["lower_right_row"]

        self.bottom = bottom
        if "bottom" in params:
            self.bottom = params["bottom"]

        self.lower_right_column = lower_right_column
        if "lower_right_column" in params:
            self.lower_right_column = params["lower_right_column"]

        self.right = right
        if "right" in params:
            self.right = params["right"]

        self.width = width
        if "width" in params:
            self.width = params["width"]

        self.height = height
        if "height" in params:
            self.height = params["height"]

        self.x = x
        if "x" in params:
            self.x = params["x"]

        self.y = y
        if "y" in params:
            self.y = params["y"]

        self.rotation_angle = rotation_angle
        if "rotation_angle" in params:
            self.rotation_angle = params["rotation_angle"]

        self.html_text = html_text
        if "html_text" in params:
            self.html_text = params["html_text"]

        self.text = text
        if "text" in params:
            self.text = params["text"]

        self.alternative_text = alternative_text
        if "alternative_text" in params:
            self.alternative_text = params["alternative_text"]

        self.text_horizontal_alignment = text_horizontal_alignment
        if "text_horizontal_alignment" in params:
            self.text_horizontal_alignment = params["text_horizontal_alignment"]

        self.text_horizontal_overflow = text_horizontal_overflow
        if "text_horizontal_overflow" in params:
            self.text_horizontal_overflow = params["text_horizontal_overflow"]

        self.text_orientation_type = text_orientation_type
        if "text_orientation_type" in params:
            self.text_orientation_type = params["text_orientation_type"]

        self.text_vertical_alignment = text_vertical_alignment
        if "text_vertical_alignment" in params:
            self.text_vertical_alignment = params["text_vertical_alignment"]

        self.text_vertical_overflow = text_vertical_overflow
        if "text_vertical_overflow" in params:
            self.text_vertical_overflow = params["text_vertical_overflow"]

        self.is_group = is_group
        if "is_group" in params:
            self.is_group = params["is_group"]

        self.is_hidden = is_hidden
        if "is_hidden" in params:
            self.is_hidden = params["is_hidden"]

        self.is_lock_aspect_ratio = is_lock_aspect_ratio
        if "is_lock_aspect_ratio" in params:
            self.is_lock_aspect_ratio = params["is_lock_aspect_ratio"]

        self.is_locked = is_locked
        if "is_locked" in params:
            self.is_locked = params["is_locked"]

        self.is_printable = is_printable
        if "is_printable" in params:
            self.is_printable = params["is_printable"]

        self.is_text_wrapped = is_text_wrapped
        if "is_text_wrapped" in params:
            self.is_text_wrapped = params["is_text_wrapped"]

        self.is_word_art = is_word_art
        if "is_word_art" in params:
            self.is_word_art = params["is_word_art"]

        self.linked_cell = linked_cell
        if "linked_cell" in params:
            self.linked_cell = params["linked_cell"]

        self.z_order_position = z_order_position
        if "z_order_position" in params:
            self.z_order_position = params["z_order_position"]

        self.font = font
        if "font" in params:
            self.font = params["font"]

        self.hyperlink = hyperlink
        if "hyperlink" in params:
            self.hyperlink = params["hyperlink"]

        self.link = link
        if "link" in params:
            self.link = params["link"]

    def __repr__(self):
        return pformat(self.container)

    def __str__(self):
        return self.__repr__()
