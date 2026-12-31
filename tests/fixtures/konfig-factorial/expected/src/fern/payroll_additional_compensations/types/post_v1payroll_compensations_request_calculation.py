

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV1PayrollCompensationsRequestCalculation(enum.StrEnum):
    CURRENT_PERIOD = "current_period"
    PREVIOUS_PERIOD = "previous_period'"

    def visit(
        self, current_period: typing.Callable[[], T_Result], previous_period: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is PostV1PayrollCompensationsRequestCalculation.CURRENT_PERIOD:
            return current_period()
        if self is PostV1PayrollCompensationsRequestCalculation.PREVIOUS_PERIOD:
            return previous_period()
