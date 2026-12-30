

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleDirection(enum.StrEnum):
    LTR = "LTR"
    RTL = "RTL"

    def visit(self, ltr: typing.Callable[[], T_Result], rtl: typing.Callable[[], T_Result]) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoStyleDirection.LTR:
            return ltr()
        if self is HtmlrenderWebkitHeadlessProtoStyleDirection.RTL:
            return rtl()
