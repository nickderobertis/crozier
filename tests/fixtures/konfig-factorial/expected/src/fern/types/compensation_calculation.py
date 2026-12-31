

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CompensationCalculation(enum.StrEnum):
    CURRENT_PERIOD = "current_period"
    PREVIOUS_PERIOD = "previous_period'"

    def visit(
        self, current_period: typing.Callable[[], T_Result], previous_period: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is CompensationCalculation.CURRENT_PERIOD:
            return current_period()
        if self is CompensationCalculation.PREVIOUS_PERIOD:
            return previous_period()
