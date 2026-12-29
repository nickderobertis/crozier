

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DigitalOutputState(enum.StrEnum):
    NOT_USED = "notUsed"
    HIGH = "high"
    LOW = "low"

    def visit(
        self,
        not_used: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
        low: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DigitalOutputState.NOT_USED:
            return not_used()
        if self is DigitalOutputState.HIGH:
            return high()
        if self is DigitalOutputState.LOW:
            return low()
