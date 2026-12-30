

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleFontStyle(enum.StrEnum):
    FONT_NORMAL = "FONT_NORMAL"
    FONT_ITALIC = "FONT_ITALIC"

    def visit(self, font_normal: typing.Callable[[], T_Result], font_italic: typing.Callable[[], T_Result]) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoStyleFontStyle.FONT_NORMAL:
            return font_normal()
        if self is HtmlrenderWebkitHeadlessProtoStyleFontStyle.FONT_ITALIC:
            return font_italic()
