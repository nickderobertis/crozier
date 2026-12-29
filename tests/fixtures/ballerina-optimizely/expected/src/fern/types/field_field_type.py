

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FieldFieldType(enum.StrEnum):
    """
    The type of the field
    """

    SELECTOR = "selector"
    TEXT = "text"
    MULTI_TEXT = "multi_text"
    RICH_TEXT = "rich_text"
    NUMBER = "number"
    HTML = "html"
    CSS = "css"
    JS = "js"
    TOGGLE = "toggle"
    DROPDOWN = "dropdown"
    MULTI_SELECT = "multi_select"
    IMAGE = "image"
    COLOR = "color"
    SLIDER = "slider"

    def visit(
        self,
        selector: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        multi_text: typing.Callable[[], T_Result],
        rich_text: typing.Callable[[], T_Result],
        number: typing.Callable[[], T_Result],
        html: typing.Callable[[], T_Result],
        css: typing.Callable[[], T_Result],
        js: typing.Callable[[], T_Result],
        toggle: typing.Callable[[], T_Result],
        dropdown: typing.Callable[[], T_Result],
        multi_select: typing.Callable[[], T_Result],
        image: typing.Callable[[], T_Result],
        color: typing.Callable[[], T_Result],
        slider: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FieldFieldType.SELECTOR:
            return selector()
        if self is FieldFieldType.TEXT:
            return text()
        if self is FieldFieldType.MULTI_TEXT:
            return multi_text()
        if self is FieldFieldType.RICH_TEXT:
            return rich_text()
        if self is FieldFieldType.NUMBER:
            return number()
        if self is FieldFieldType.HTML:
            return html()
        if self is FieldFieldType.CSS:
            return css()
        if self is FieldFieldType.JS:
            return js()
        if self is FieldFieldType.TOGGLE:
            return toggle()
        if self is FieldFieldType.DROPDOWN:
            return dropdown()
        if self is FieldFieldType.MULTI_SELECT:
            return multi_select()
        if self is FieldFieldType.IMAGE:
            return image()
        if self is FieldFieldType.COLOR:
            return color()
        if self is FieldFieldType.SLIDER:
            return slider()
