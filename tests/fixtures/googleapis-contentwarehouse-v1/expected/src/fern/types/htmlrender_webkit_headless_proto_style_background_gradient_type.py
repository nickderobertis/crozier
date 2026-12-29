

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleBackgroundGradientType(enum.StrEnum):
    LINEAR = "LINEAR"
    RADIAL = "RADIAL"

    def visit(self, linear: typing.Callable[[], T_Result], radial: typing.Callable[[], T_Result]) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoStyleBackgroundGradientType.LINEAR:
            return linear()
        if self is HtmlrenderWebkitHeadlessProtoStyleBackgroundGradientType.RADIAL:
            return radial()
