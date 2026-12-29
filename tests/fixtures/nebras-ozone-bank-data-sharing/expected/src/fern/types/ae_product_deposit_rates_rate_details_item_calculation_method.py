

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductDepositRatesRateDetailsItemCalculationMethod(enum.StrEnum):
    """
    The balance used to calculate the interest or profit.
    """

    DAILY_CLOSING_BALANCE = "DailyClosingBalance"
    MINIMUM_MONTHLY_BALANCE = "MinimumMonthlyBalance"
    AVERAGE_DAILY_BALANCE = "AverageDailyBalance"
    AVERAGE_MONTHLY_BALANCE = "AverageMonthlyBalance"
    ACCOUNT_OPENING_BALANCE = "AccountOpeningBalance"
    NOT_APPLICABLE = "NotApplicable"
    OTHER = "Other"

    def visit(
        self,
        daily_closing_balance: typing.Callable[[], T_Result],
        minimum_monthly_balance: typing.Callable[[], T_Result],
        average_daily_balance: typing.Callable[[], T_Result],
        average_monthly_balance: typing.Callable[[], T_Result],
        account_opening_balance: typing.Callable[[], T_Result],
        not_applicable: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeProductDepositRatesRateDetailsItemCalculationMethod.DAILY_CLOSING_BALANCE:
            return daily_closing_balance()
        if self is AeProductDepositRatesRateDetailsItemCalculationMethod.MINIMUM_MONTHLY_BALANCE:
            return minimum_monthly_balance()
        if self is AeProductDepositRatesRateDetailsItemCalculationMethod.AVERAGE_DAILY_BALANCE:
            return average_daily_balance()
        if self is AeProductDepositRatesRateDetailsItemCalculationMethod.AVERAGE_MONTHLY_BALANCE:
            return average_monthly_balance()
        if self is AeProductDepositRatesRateDetailsItemCalculationMethod.ACCOUNT_OPENING_BALANCE:
            return account_opening_balance()
        if self is AeProductDepositRatesRateDetailsItemCalculationMethod.NOT_APPLICABLE:
            return not_applicable()
        if self is AeProductDepositRatesRateDetailsItemCalculationMethod.OTHER:
            return other()
