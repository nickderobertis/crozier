

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RRuleFreq(enum.StrEnum):
    YEARLY = "YEARLY"
    MONTHLY = "MONTHLY"
    WEEKLY = "WEEKLY"
    DAILY = "DAILY"
    HOURLY = "HOURLY"
    MINUTELY = "MINUTELY"
    SECONDLY = "SECONDLY"

    def visit(
        self,
        yearly: typing.Callable[[], T_Result],
        monthly: typing.Callable[[], T_Result],
        weekly: typing.Callable[[], T_Result],
        daily: typing.Callable[[], T_Result],
        hourly: typing.Callable[[], T_Result],
        minutely: typing.Callable[[], T_Result],
        secondly: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RRuleFreq.YEARLY:
            return yearly()
        if self is RRuleFreq.MONTHLY:
            return monthly()
        if self is RRuleFreq.WEEKLY:
            return weekly()
        if self is RRuleFreq.DAILY:
            return daily()
        if self is RRuleFreq.HOURLY:
            return hourly()
        if self is RRuleFreq.MINUTELY:
            return minutely()
        if self is RRuleFreq.SECONDLY:
            return secondly()
