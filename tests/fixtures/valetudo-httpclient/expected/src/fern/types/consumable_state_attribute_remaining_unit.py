

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConsumableStateAttributeRemainingUnit(enum.StrEnum):
    PERCENT = "percent"
    MINUTES = "minutes"

    def visit(self, percent: typing.Callable[[], T_Result], minutes: typing.Callable[[], T_Result]) -> T_Result:
        if self is ConsumableStateAttributeRemainingUnit.PERCENT:
            return percent()
        if self is ConsumableStateAttributeRemainingUnit.MINUTES:
            return minutes()
