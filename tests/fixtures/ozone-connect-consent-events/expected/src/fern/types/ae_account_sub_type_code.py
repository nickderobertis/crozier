

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeAccountSubTypeCode(enum.StrEnum):
    """
    Specifies the sub type of account (product family group)
    """

    CURRENT_ACCOUNT = "CurrentAccount"
    SAVINGS = "Savings"
    CREDIT_CARD = "CreditCard"
    MORTGAGE = "Mortgage"
    FINANCE = "Finance"

    def visit(
        self,
        current_account: typing.Callable[[], T_Result],
        savings: typing.Callable[[], T_Result],
        credit_card: typing.Callable[[], T_Result],
        mortgage: typing.Callable[[], T_Result],
        finance: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeAccountSubTypeCode.CURRENT_ACCOUNT:
            return current_account()
        if self is AeAccountSubTypeCode.SAVINGS:
            return savings()
        if self is AeAccountSubTypeCode.CREDIT_CARD:
            return credit_card()
        if self is AeAccountSubTypeCode.MORTGAGE:
            return mortgage()
        if self is AeAccountSubTypeCode.FINANCE:
            return finance()
