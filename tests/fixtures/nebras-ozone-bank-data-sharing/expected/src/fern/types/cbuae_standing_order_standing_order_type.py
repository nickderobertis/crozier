

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeStandingOrderStandingOrderType(enum.StrEnum):
    """
    The type of Standing Order.
    """

    BETWEEN_MY_ACCOUNTS = "BetweenMyAccounts"
    SAME_BANK_TRANSFER = "SameBankTransfer"
    LOCAL_BANK_TRANSFER = "LocalBankTransfer"
    INTERNATIONAL_TRANSFER = "InternationalTransfer"
    CHARITY = "Charity"

    def visit(
        self,
        between_my_accounts: typing.Callable[[], T_Result],
        same_bank_transfer: typing.Callable[[], T_Result],
        local_bank_transfer: typing.Callable[[], T_Result],
        international_transfer: typing.Callable[[], T_Result],
        charity: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CbuaeStandingOrderStandingOrderType.BETWEEN_MY_ACCOUNTS:
            return between_my_accounts()
        if self is CbuaeStandingOrderStandingOrderType.SAME_BANK_TRANSFER:
            return same_bank_transfer()
        if self is CbuaeStandingOrderStandingOrderType.LOCAL_BANK_TRANSFER:
            return local_bank_transfer()
        if self is CbuaeStandingOrderStandingOrderType.INTERNATIONAL_TRANSFER:
            return international_transfer()
        if self is CbuaeStandingOrderStandingOrderType.CHARITY:
            return charity()
