

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScheduledJobUpdateFrequency(enum.StrEnum):
    DAILY = "daily"
    WEEKLY = "weekly"

    def visit(self, daily: typing.Callable[[], T_Result], weekly: typing.Callable[[], T_Result]) -> T_Result:
        if self is ScheduledJobUpdateFrequency.DAILY:
            return daily()
        if self is ScheduledJobUpdateFrequency.WEEKLY:
            return weekly()
