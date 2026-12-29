

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MoneyMovementType(enum.StrEnum):
    """
    The type of the money movement.
    """

    DEBIT = "DEBIT"
    CREDIT = "CREDIT"

    def visit(self, debit: typing.Callable[[], T_Result], credit: typing.Callable[[], T_Result]) -> T_Result:
        if self is MoneyMovementType.DEBIT:
            return debit()
        if self is MoneyMovementType.CREDIT:
            return credit()
