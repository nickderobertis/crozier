

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RichsnippetsPageMapSrc(enum.StrEnum):
    REGULAR = "REGULAR"
    KOREA_RICH = "KOREA_RICH"

    def visit(self, regular: typing.Callable[[], T_Result], korea_rich: typing.Callable[[], T_Result]) -> T_Result:
        if self is RichsnippetsPageMapSrc.REGULAR:
            return regular()
        if self is RichsnippetsPageMapSrc.KOREA_RICH:
            return korea_rich()
