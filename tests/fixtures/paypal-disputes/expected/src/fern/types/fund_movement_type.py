

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FundMovementType(enum.StrEnum):
    """
    The type of the money movement.
    """

    DEBIT = "DEBIT"
    CREDIT = "CREDIT"

    def visit(self, debit: typing.Callable[[], T_Result], credit: typing.Callable[[], T_Result]) -> T_Result:
        if self is FundMovementType.DEBIT:
            return debit()
        if self is FundMovementType.CREDIT:
            return credit()
