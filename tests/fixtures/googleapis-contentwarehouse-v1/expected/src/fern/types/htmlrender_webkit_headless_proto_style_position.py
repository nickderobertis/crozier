

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStylePosition(enum.StrEnum):
    POSITION_STATIC = "POSITION_STATIC"
    POSITION_RELATIVE = "POSITION_RELATIVE"
    POSITION_ABSOLUTE = "POSITION_ABSOLUTE"
    POSITION_FIXED = "POSITION_FIXED"

    def visit(
        self,
        position_static: typing.Callable[[], T_Result],
        position_relative: typing.Callable[[], T_Result],
        position_absolute: typing.Callable[[], T_Result],
        position_fixed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoStylePosition.POSITION_STATIC:
            return position_static()
        if self is HtmlrenderWebkitHeadlessProtoStylePosition.POSITION_RELATIVE:
            return position_relative()
        if self is HtmlrenderWebkitHeadlessProtoStylePosition.POSITION_ABSOLUTE:
            return position_absolute()
        if self is HtmlrenderWebkitHeadlessProtoStylePosition.POSITION_FIXED:
            return position_fixed()
