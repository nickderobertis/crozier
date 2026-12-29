

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeCreditDebitIndicator(enum.StrEnum):
    """
    Indicates whether a given balance, transaction, or summarized amount is a credit or a debit.
    """

    CREDIT = "Credit"
    DEBIT = "Debit"

    def visit(self, credit: typing.Callable[[], T_Result], debit: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeCreditDebitIndicator.CREDIT:
            return credit()
        if self is AeCreditDebitIndicator.DEBIT:
            return debit()
