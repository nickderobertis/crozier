

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeExternalAccountSubTypeCode(enum.StrEnum):
    """
    Specifies the sub type of account (product family group).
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
        if self is AeExternalAccountSubTypeCode.CURRENT_ACCOUNT:
            return current_account()
        if self is AeExternalAccountSubTypeCode.SAVINGS:
            return savings()
        if self is AeExternalAccountSubTypeCode.CREDIT_CARD:
            return credit_card()
        if self is AeExternalAccountSubTypeCode.MORTGAGE:
            return mortgage()
        if self is AeExternalAccountSubTypeCode.FINANCE:
            return finance()
