

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CashType(enum.StrEnum):
    """
    The type of the account (always cashAccount).
    """

    CASH_ACCOUNT = "cashAccount"

    def visit(self, cash_account: typing.Callable[[], T_Result]) -> T_Result:
        if self is CashType.CASH_ACCOUNT:
            return cash_account()
