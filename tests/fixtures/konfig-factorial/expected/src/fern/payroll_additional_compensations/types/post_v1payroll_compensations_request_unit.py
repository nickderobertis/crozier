

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV1PayrollCompensationsRequestUnit(enum.StrEnum):
    MONEY = "money"
    UNITS = "units"

    def visit(self, money: typing.Callable[[], T_Result], units: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostV1PayrollCompensationsRequestUnit.MONEY:
            return money()
        if self is PostV1PayrollCompensationsRequestUnit.UNITS:
            return units()
