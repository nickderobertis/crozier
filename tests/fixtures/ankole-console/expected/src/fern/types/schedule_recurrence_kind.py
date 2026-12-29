

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScheduleRecurrenceKind(enum.StrEnum):
    CRON = "cron"
    EVERY = "every"

    def visit(self, cron: typing.Callable[[], T_Result], every: typing.Callable[[], T_Result]) -> T_Result:
        if self is ScheduleRecurrenceKind.CRON:
            return cron()
        if self is ScheduleRecurrenceKind.EVERY:
            return every()
