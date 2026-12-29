

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleBackgroundSize(enum.StrEnum):
    CONTAIN = "CONTAIN"
    COVER = "COVER"
    SIZE_LENGTH = "SIZE_LENGTH"
    SIZE_NONE = "SIZE_NONE"

    def visit(
        self,
        contain: typing.Callable[[], T_Result],
        cover: typing.Callable[[], T_Result],
        size_length: typing.Callable[[], T_Result],
        size_none: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoStyleBackgroundSize.CONTAIN:
            return contain()
        if self is HtmlrenderWebkitHeadlessProtoStyleBackgroundSize.COVER:
            return cover()
        if self is HtmlrenderWebkitHeadlessProtoStyleBackgroundSize.SIZE_LENGTH:
            return size_length()
        if self is HtmlrenderWebkitHeadlessProtoStyleBackgroundSize.SIZE_NONE:
            return size_none()
