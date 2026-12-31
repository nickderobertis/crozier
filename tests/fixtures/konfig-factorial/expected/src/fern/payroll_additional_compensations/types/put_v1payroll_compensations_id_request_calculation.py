

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV1PayrollCompensationsIdRequestCalculation(enum.StrEnum):
    CURRENT_PERIOD = "current_period"
    PREVIOUS_PERIOD = "previous_period'"

    def visit(
        self, current_period: typing.Callable[[], T_Result], previous_period: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is PutV1PayrollCompensationsIdRequestCalculation.CURRENT_PERIOD:
            return current_period()
        if self is PutV1PayrollCompensationsIdRequestCalculation.PREVIOUS_PERIOD:
            return previous_period()
