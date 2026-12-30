

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OpenPositionsSide(enum.StrEnum):
    """
    The side of the trade.
    """

    LONG = "long"
    SHORT = "short"

    def visit(self, long_: typing.Callable[[], T_Result], short: typing.Callable[[], T_Result]) -> T_Result:
        if self is OpenPositionsSide.LONG:
            return long_()
        if self is OpenPositionsSide.SHORT:
            return short()
