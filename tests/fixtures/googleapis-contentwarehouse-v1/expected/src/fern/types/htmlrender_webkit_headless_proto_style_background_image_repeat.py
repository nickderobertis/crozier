

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleBackgroundImageRepeat(enum.StrEnum):
    NO_REPEAT = "NO_REPEAT"
    REPEAT = "REPEAT"
    REPEAT_X = "REPEAT_X"
    REPEAT_Y = "REPEAT_Y"

    def visit(
        self,
        no_repeat: typing.Callable[[], T_Result],
        repeat: typing.Callable[[], T_Result],
        repeat_x: typing.Callable[[], T_Result],
        repeat_y: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoStyleBackgroundImageRepeat.NO_REPEAT:
            return no_repeat()
        if self is HtmlrenderWebkitHeadlessProtoStyleBackgroundImageRepeat.REPEAT:
            return repeat()
        if self is HtmlrenderWebkitHeadlessProtoStyleBackgroundImageRepeat.REPEAT_X:
            return repeat_x()
        if self is HtmlrenderWebkitHeadlessProtoStyleBackgroundImageRepeat.REPEAT_Y:
            return repeat_y()
