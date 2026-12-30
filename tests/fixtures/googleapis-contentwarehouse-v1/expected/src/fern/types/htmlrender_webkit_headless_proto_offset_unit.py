

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoOffsetUnit(enum.StrEnum):
    PIXELS = "PIXELS"
    PERCENT = "PERCENT"

    def visit(self, pixels: typing.Callable[[], T_Result], percent: typing.Callable[[], T_Result]) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoOffsetUnit.PIXELS:
            return pixels()
        if self is HtmlrenderWebkitHeadlessProtoOffsetUnit.PERCENT:
            return percent()
