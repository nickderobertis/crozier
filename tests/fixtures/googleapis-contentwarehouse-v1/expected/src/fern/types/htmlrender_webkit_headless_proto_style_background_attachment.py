

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleBackgroundAttachment(enum.StrEnum):
    SCROLL = "SCROLL"
    FIXED = "FIXED"

    def visit(self, scroll: typing.Callable[[], T_Result], fixed: typing.Callable[[], T_Result]) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoStyleBackgroundAttachment.SCROLL:
            return scroll()
        if self is HtmlrenderWebkitHeadlessProtoStyleBackgroundAttachment.FIXED:
            return fixed()
