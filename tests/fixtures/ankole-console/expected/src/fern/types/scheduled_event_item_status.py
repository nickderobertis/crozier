

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScheduledEventItemStatus(enum.StrEnum):
    SCHEDULED = "scheduled"
    FIRING = "firing"
    FIRED = "fired"
    CANCELLED = "cancelled"
    FAILED = "failed"

    def visit(
        self,
        scheduled: typing.Callable[[], T_Result],
        firing: typing.Callable[[], T_Result],
        fired: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ScheduledEventItemStatus.SCHEDULED:
            return scheduled()
        if self is ScheduledEventItemStatus.FIRING:
            return firing()
        if self is ScheduledEventItemStatus.FIRED:
            return fired()
        if self is ScheduledEventItemStatus.CANCELLED:
            return cancelled()
        if self is ScheduledEventItemStatus.FAILED:
            return failed()
