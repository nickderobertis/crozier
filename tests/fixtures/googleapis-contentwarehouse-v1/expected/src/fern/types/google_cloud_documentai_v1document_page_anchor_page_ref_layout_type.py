

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudDocumentaiV1DocumentPageAnchorPageRefLayoutType(enum.StrEnum):
    """
    Optional. The type of the layout element that is being referenced if any.
    """

    LAYOUT_TYPE_UNSPECIFIED = "LAYOUT_TYPE_UNSPECIFIED"
    BLOCK = "BLOCK"
    PARAGRAPH = "PARAGRAPH"
    LINE = "LINE"
    TOKEN = "TOKEN"
    VISUAL_ELEMENT = "VISUAL_ELEMENT"
    TABLE = "TABLE"
    FORM_FIELD = "FORM_FIELD"

    def visit(
        self,
        layout_type_unspecified: typing.Callable[[], T_Result],
        block: typing.Callable[[], T_Result],
        paragraph: typing.Callable[[], T_Result],
        line: typing.Callable[[], T_Result],
        token: typing.Callable[[], T_Result],
        visual_element: typing.Callable[[], T_Result],
        table: typing.Callable[[], T_Result],
        form_field: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudDocumentaiV1DocumentPageAnchorPageRefLayoutType.LAYOUT_TYPE_UNSPECIFIED:
            return layout_type_unspecified()
        if self is GoogleCloudDocumentaiV1DocumentPageAnchorPageRefLayoutType.BLOCK:
            return block()
        if self is GoogleCloudDocumentaiV1DocumentPageAnchorPageRefLayoutType.PARAGRAPH:
            return paragraph()
        if self is GoogleCloudDocumentaiV1DocumentPageAnchorPageRefLayoutType.LINE:
            return line()
        if self is GoogleCloudDocumentaiV1DocumentPageAnchorPageRefLayoutType.TOKEN:
            return token()
        if self is GoogleCloudDocumentaiV1DocumentPageAnchorPageRefLayoutType.VISUAL_ELEMENT:
            return visual_element()
        if self is GoogleCloudDocumentaiV1DocumentPageAnchorPageRefLayoutType.TABLE:
            return table()
        if self is GoogleCloudDocumentaiV1DocumentPageAnchorPageRefLayoutType.FORM_FIELD:
            return form_field()
