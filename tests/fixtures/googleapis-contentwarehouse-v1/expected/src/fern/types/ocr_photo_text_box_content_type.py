

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OcrPhotoTextBoxContentType(enum.StrEnum):
    """
    Content type for this box.
    """

    TEXT = "TEXT"
    HANDWRITTEN_TEXT = "HANDWRITTEN_TEXT"
    IMAGE = "IMAGE"
    LINE_DRAWING = "LINE_DRAWING"
    SEPARATOR = "SEPARATOR"
    UNREADABLE_TEXT = "UNREADABLE_TEXT"
    FORMULA = "FORMULA"
    HANDWRITTEN_FORMULA = "HANDWRITTEN_FORMULA"
    NOT_ANNOTATED = "NOT_ANNOTATED"
    SIGNATURE = "SIGNATURE"
    DIAGRAM2D = "DIAGRAM_2D"
    DIAGRAM_OTHER = "DIAGRAM_OTHER"
    UNKNOWN = "UNKNOWN"
    CUSTOM = "CUSTOM"

    def visit(
        self,
        text: typing.Callable[[], T_Result],
        handwritten_text: typing.Callable[[], T_Result],
        image: typing.Callable[[], T_Result],
        line_drawing: typing.Callable[[], T_Result],
        separator: typing.Callable[[], T_Result],
        unreadable_text: typing.Callable[[], T_Result],
        formula: typing.Callable[[], T_Result],
        handwritten_formula: typing.Callable[[], T_Result],
        not_annotated: typing.Callable[[], T_Result],
        signature: typing.Callable[[], T_Result],
        diagram2d: typing.Callable[[], T_Result],
        diagram_other: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OcrPhotoTextBoxContentType.TEXT:
            return text()
        if self is OcrPhotoTextBoxContentType.HANDWRITTEN_TEXT:
            return handwritten_text()
        if self is OcrPhotoTextBoxContentType.IMAGE:
            return image()
        if self is OcrPhotoTextBoxContentType.LINE_DRAWING:
            return line_drawing()
        if self is OcrPhotoTextBoxContentType.SEPARATOR:
            return separator()
        if self is OcrPhotoTextBoxContentType.UNREADABLE_TEXT:
            return unreadable_text()
        if self is OcrPhotoTextBoxContentType.FORMULA:
            return formula()
        if self is OcrPhotoTextBoxContentType.HANDWRITTEN_FORMULA:
            return handwritten_formula()
        if self is OcrPhotoTextBoxContentType.NOT_ANNOTATED:
            return not_annotated()
        if self is OcrPhotoTextBoxContentType.SIGNATURE:
            return signature()
        if self is OcrPhotoTextBoxContentType.DIAGRAM2D:
            return diagram2d()
        if self is OcrPhotoTextBoxContentType.DIAGRAM_OTHER:
            return diagram_other()
        if self is OcrPhotoTextBoxContentType.UNKNOWN:
            return unknown()
        if self is OcrPhotoTextBoxContentType.CUSTOM:
            return custom()
