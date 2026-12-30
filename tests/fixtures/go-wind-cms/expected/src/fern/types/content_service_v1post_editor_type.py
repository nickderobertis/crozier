

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContentServiceV1PostEditorType(enum.StrEnum):
    """
    编辑器类型
    """

    EDITOR_TYPE_UNSPECIFIED = "EDITOR_TYPE_UNSPECIFIED"
    EDITOR_TYPE_MARKDOWN = "EDITOR_TYPE_MARKDOWN"
    EDITOR_TYPE_RICH_TEXT = "EDITOR_TYPE_RICH_TEXT"
    EDITOR_TYPE_PLAIN_TEXT = "EDITOR_TYPE_PLAIN_TEXT"
    EDITOR_TYPE_CODE = "EDITOR_TYPE_CODE"
    EDITOR_TYPE_JSON_BLOCK = "EDITOR_TYPE_JSON_BLOCK"
    EDITOR_TYPE_VISUAL_BUILDER = "EDITOR_TYPE_VISUAL_BUILDER"

    def visit(
        self,
        editor_type_unspecified: typing.Callable[[], T_Result],
        editor_type_markdown: typing.Callable[[], T_Result],
        editor_type_rich_text: typing.Callable[[], T_Result],
        editor_type_plain_text: typing.Callable[[], T_Result],
        editor_type_code: typing.Callable[[], T_Result],
        editor_type_json_block: typing.Callable[[], T_Result],
        editor_type_visual_builder: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContentServiceV1PostEditorType.EDITOR_TYPE_UNSPECIFIED:
            return editor_type_unspecified()
        if self is ContentServiceV1PostEditorType.EDITOR_TYPE_MARKDOWN:
            return editor_type_markdown()
        if self is ContentServiceV1PostEditorType.EDITOR_TYPE_RICH_TEXT:
            return editor_type_rich_text()
        if self is ContentServiceV1PostEditorType.EDITOR_TYPE_PLAIN_TEXT:
            return editor_type_plain_text()
        if self is ContentServiceV1PostEditorType.EDITOR_TYPE_CODE:
            return editor_type_code()
        if self is ContentServiceV1PostEditorType.EDITOR_TYPE_JSON_BLOCK:
            return editor_type_json_block()
        if self is ContentServiceV1PostEditorType.EDITOR_TYPE_VISUAL_BUILDER:
            return editor_type_visual_builder()
