

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleTextDecoration(enum.StrEnum):
    NONE = "NONE"
    UNDERLINED = "UNDERLINED"
    LINE_THROUGH = "LINE_THROUGH"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        underlined: typing.Callable[[], T_Result],
        line_through: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoStyleTextDecoration.NONE:
            return none()
        if self is HtmlrenderWebkitHeadlessProtoStyleTextDecoration.UNDERLINED:
            return underlined()
        if self is HtmlrenderWebkitHeadlessProtoStyleTextDecoration.LINE_THROUGH:
            return line_through()
