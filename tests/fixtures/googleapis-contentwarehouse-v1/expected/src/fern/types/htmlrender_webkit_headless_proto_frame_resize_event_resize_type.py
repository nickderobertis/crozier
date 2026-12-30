

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoFrameResizeEventResizeType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    AUTOMATIC_FRAME_EXPANSION_TO_CONTENT_WIDTH = "AUTOMATIC_FRAME_EXPANSION_TO_CONTENT_WIDTH"
    AUTOMATIC_FRAME_EXPANSION_TO_CONTENT_HEIGHT = "AUTOMATIC_FRAME_EXPANSION_TO_CONTENT_HEIGHT"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        automatic_frame_expansion_to_content_width: typing.Callable[[], T_Result],
        automatic_frame_expansion_to_content_height: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoFrameResizeEventResizeType.UNKNOWN:
            return unknown()
        if self is HtmlrenderWebkitHeadlessProtoFrameResizeEventResizeType.AUTOMATIC_FRAME_EXPANSION_TO_CONTENT_WIDTH:
            return automatic_frame_expansion_to_content_width()
        if self is HtmlrenderWebkitHeadlessProtoFrameResizeEventResizeType.AUTOMATIC_FRAME_EXPANSION_TO_CONTENT_HEIGHT:
            return automatic_frame_expansion_to_content_height()
