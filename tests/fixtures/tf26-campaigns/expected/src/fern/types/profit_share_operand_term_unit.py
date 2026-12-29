

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProfitShareOperandTermUnit(enum.StrEnum):
    DAY = "day"
    MONTH = "month"

    def visit(self, day: typing.Callable[[], T_Result], month: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProfitShareOperandTermUnit.DAY:
            return day()
        if self is ProfitShareOperandTermUnit.MONTH:
            return month()
