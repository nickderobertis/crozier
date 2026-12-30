

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransactionType(enum.StrEnum):
    """
    Credit transaction types.
    """

    PURCHASE = "purchase"
    USAGE = "usage"
    REFUND = "refund"
    BONUS = "bonus"

    def visit(
        self,
        purchase: typing.Callable[[], T_Result],
        usage: typing.Callable[[], T_Result],
        refund: typing.Callable[[], T_Result],
        bonus: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TransactionType.PURCHASE:
            return purchase()
        if self is TransactionType.USAGE:
            return usage()
        if self is TransactionType.REFUND:
            return refund()
        if self is TransactionType.BONUS:
            return bonus()
