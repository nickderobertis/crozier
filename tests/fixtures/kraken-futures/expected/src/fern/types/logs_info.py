

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogsInfo(enum.StrEnum):
    """
    Short description of the entry.
    """

    FUTURES_TRADE = "futures trade"
    LIQUIDATION = "liquidation"
    ASSIGNOR = "assignor"
    ASSIGNEE = "assignee"
    UNWIND_COUNTERPARTY = "unwind counterparty"
    UNWIND_BANKRUPT = "unwind bankrupt"
    COVERED_LIQUIDATION = "covered liquidation"
    FUNDING_RATE_CHANGE = "funding rate change"
    CONVERSION = "conversion"
    INTEREST_PAYMENT = "interest payment"
    TRANSFER = "transfer"
    CROSS_EXCHANGE_TRANSFER = "cross-exchange transfer"

    def visit(
        self,
        futures_trade: typing.Callable[[], T_Result],
        liquidation: typing.Callable[[], T_Result],
        assignor: typing.Callable[[], T_Result],
        assignee: typing.Callable[[], T_Result],
        unwind_counterparty: typing.Callable[[], T_Result],
        unwind_bankrupt: typing.Callable[[], T_Result],
        covered_liquidation: typing.Callable[[], T_Result],
        funding_rate_change: typing.Callable[[], T_Result],
        conversion: typing.Callable[[], T_Result],
        interest_payment: typing.Callable[[], T_Result],
        transfer: typing.Callable[[], T_Result],
        cross_exchange_transfer: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogsInfo.FUTURES_TRADE:
            return futures_trade()
        if self is LogsInfo.LIQUIDATION:
            return liquidation()
        if self is LogsInfo.ASSIGNOR:
            return assignor()
        if self is LogsInfo.ASSIGNEE:
            return assignee()
        if self is LogsInfo.UNWIND_COUNTERPARTY:
            return unwind_counterparty()
        if self is LogsInfo.UNWIND_BANKRUPT:
            return unwind_bankrupt()
        if self is LogsInfo.COVERED_LIQUIDATION:
            return covered_liquidation()
        if self is LogsInfo.FUNDING_RATE_CHANGE:
            return funding_rate_change()
        if self is LogsInfo.CONVERSION:
            return conversion()
        if self is LogsInfo.INTEREST_PAYMENT:
            return interest_payment()
        if self is LogsInfo.TRANSFER:
            return transfer()
        if self is LogsInfo.CROSS_EXCHANGE_TRANSFER:
            return cross_exchange_transfer()
