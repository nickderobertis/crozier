

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetPortfoliosIdPerformanceTimeSeriesRequestInterval(enum.StrEnum):
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"
    QUARTERLY = "quarterly"
    YEARLY = "yearly"

    def visit(
        self,
        daily: typing.Callable[[], T_Result],
        weekly: typing.Callable[[], T_Result],
        monthly: typing.Callable[[], T_Result],
        quarterly: typing.Callable[[], T_Result],
        yearly: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetPortfoliosIdPerformanceTimeSeriesRequestInterval.DAILY:
            return daily()
        if self is GetPortfoliosIdPerformanceTimeSeriesRequestInterval.WEEKLY:
            return weekly()
        if self is GetPortfoliosIdPerformanceTimeSeriesRequestInterval.MONTHLY:
            return monthly()
        if self is GetPortfoliosIdPerformanceTimeSeriesRequestInterval.QUARTERLY:
            return quarterly()
        if self is GetPortfoliosIdPerformanceTimeSeriesRequestInterval.YEARLY:
            return yearly()
