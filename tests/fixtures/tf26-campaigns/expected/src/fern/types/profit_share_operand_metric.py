

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProfitShareOperandMetric(enum.StrEnum):
    NET_PROFIT = "net_profit"
    GROSS_PROFIT = "gross_profit"
    NET_ANNUAL_RATE = "net_annual_rate"
    GROSS_ANNUAL_RATE = "gross_annual_rate"

    def visit(
        self,
        net_profit: typing.Callable[[], T_Result],
        gross_profit: typing.Callable[[], T_Result],
        net_annual_rate: typing.Callable[[], T_Result],
        gross_annual_rate: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProfitShareOperandMetric.NET_PROFIT:
            return net_profit()
        if self is ProfitShareOperandMetric.GROSS_PROFIT:
            return gross_profit()
        if self is ProfitShareOperandMetric.NET_ANNUAL_RATE:
            return net_annual_rate()
        if self is ProfitShareOperandMetric.GROSS_ANNUAL_RATE:
            return gross_annual_rate()
