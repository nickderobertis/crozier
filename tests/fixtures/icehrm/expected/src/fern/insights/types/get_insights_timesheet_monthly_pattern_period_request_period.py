

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod(enum.StrEnum):
    ONE_YEAR = "1year"
    SIX_MONTHS = "6months"
    TWO_YEARS = "2years"
    THREE_YEARS = "3years"
    ALL = "all"

    def visit(
        self,
        one_year: typing.Callable[[], T_Result],
        six_months: typing.Callable[[], T_Result],
        two_years: typing.Callable[[], T_Result],
        three_years: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod.ONE_YEAR:
            return one_year()
        if self is GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod.SIX_MONTHS:
            return six_months()
        if self is GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod.TWO_YEARS:
            return two_years()
        if self is GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod.THREE_YEARS:
            return three_years()
        if self is GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod.ALL:
            return all_()
