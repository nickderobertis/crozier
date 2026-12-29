

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeFlags(enum.StrEnum):
    """
    The flag of a transaction
    """

    CASHBACK = "Cashback"
    PAYROLL = "Payroll"
    DIRECT_DEBIT = "DirectDebit"
    STANDING_ORDER = "StandingOrder"
    FINANCE = "Finance"
    DIVIDEND = "Dividend"
    OPEN_FINANCE = "OpenFinance"

    def visit(
        self,
        cashback: typing.Callable[[], T_Result],
        payroll: typing.Callable[[], T_Result],
        direct_debit: typing.Callable[[], T_Result],
        standing_order: typing.Callable[[], T_Result],
        finance: typing.Callable[[], T_Result],
        dividend: typing.Callable[[], T_Result],
        open_finance: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CbuaeFlags.CASHBACK:
            return cashback()
        if self is CbuaeFlags.PAYROLL:
            return payroll()
        if self is CbuaeFlags.DIRECT_DEBIT:
            return direct_debit()
        if self is CbuaeFlags.STANDING_ORDER:
            return standing_order()
        if self is CbuaeFlags.FINANCE:
            return finance()
        if self is CbuaeFlags.DIVIDEND:
            return dividend()
        if self is CbuaeFlags.OPEN_FINANCE:
            return open_finance()
