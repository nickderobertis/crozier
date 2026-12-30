

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV1PayrollCompensationsIdRequestUnit(enum.StrEnum):
    MONEY = "money"
    UNITS = "units"

    def visit(self, money: typing.Callable[[], T_Result], units: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutV1PayrollCompensationsIdRequestUnit.MONEY:
            return money()
        if self is PutV1PayrollCompensationsIdRequestUnit.UNITS:
            return units()
