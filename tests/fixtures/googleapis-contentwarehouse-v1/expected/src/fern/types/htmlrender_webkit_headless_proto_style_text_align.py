

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleTextAlign(enum.StrEnum):
    DEFAULT_TASTART = "DEFAULT_TASTART"
    LEFT = "LEFT"
    RIGHT = "RIGHT"
    CENTER = "CENTER"
    JUSTIFY = "JUSTIFY"
    WEBKIT_LEFT = "WEBKIT_LEFT"
    WEBKIT_RIGHT = "WEBKIT_RIGHT"
    WEBKIT_CENTER = "WEBKIT_CENTER"
    TAEND = "TAEND"

    def visit(
        self,
        default_tastart: typing.Callable[[], T_Result],
        left: typing.Callable[[], T_Result],
        right: typing.Callable[[], T_Result],
        center: typing.Callable[[], T_Result],
        justify: typing.Callable[[], T_Result],
        webkit_left: typing.Callable[[], T_Result],
        webkit_right: typing.Callable[[], T_Result],
        webkit_center: typing.Callable[[], T_Result],
        taend: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoStyleTextAlign.DEFAULT_TASTART:
            return default_tastart()
        if self is HtmlrenderWebkitHeadlessProtoStyleTextAlign.LEFT:
            return left()
        if self is HtmlrenderWebkitHeadlessProtoStyleTextAlign.RIGHT:
            return right()
        if self is HtmlrenderWebkitHeadlessProtoStyleTextAlign.CENTER:
            return center()
        if self is HtmlrenderWebkitHeadlessProtoStyleTextAlign.JUSTIFY:
            return justify()
        if self is HtmlrenderWebkitHeadlessProtoStyleTextAlign.WEBKIT_LEFT:
            return webkit_left()
        if self is HtmlrenderWebkitHeadlessProtoStyleTextAlign.WEBKIT_RIGHT:
            return webkit_right()
        if self is HtmlrenderWebkitHeadlessProtoStyleTextAlign.WEBKIT_CENTER:
            return webkit_center()
        if self is HtmlrenderWebkitHeadlessProtoStyleTextAlign.TAEND:
            return taend()
