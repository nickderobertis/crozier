

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleDisplay(enum.StrEnum):
    BLOCK = "BLOCK"
    INLINE = "INLINE"
    INLINE_BLOCK = "INLINE_BLOCK"

    def visit(
        self,
        block: typing.Callable[[], T_Result],
        inline: typing.Callable[[], T_Result],
        inline_block: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoStyleDisplay.BLOCK:
            return block()
        if self is HtmlrenderWebkitHeadlessProtoStyleDisplay.INLINE:
            return inline()
        if self is HtmlrenderWebkitHeadlessProtoStyleDisplay.INLINE_BLOCK:
            return inline_block()
