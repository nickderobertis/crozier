

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CronScheduleItemStatus(enum.StrEnum):
    ACTIVE = "active"
    PAUSED = "paused"
    DELETED = "deleted"
    COMPLETED = "completed"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        deleted: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CronScheduleItemStatus.ACTIVE:
            return active()
        if self is CronScheduleItemStatus.PAUSED:
            return paused()
        if self is CronScheduleItemStatus.DELETED:
            return deleted()
        if self is CronScheduleItemStatus.COMPLETED:
            return completed()
