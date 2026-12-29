

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskTriggerType(enum.StrEnum):
    MANUAL = "MANUAL"
    FILESYSTEM_CHANGE = "FILESYSTEM_CHANGE"
    CRON = "CRON"
    SYSTEM_EVENT = "SYSTEM_EVENT"
    OTHER_TASK = "OTHER_TASK"

    def visit(
        self,
        manual: typing.Callable[[], T_Result],
        filesystem_change: typing.Callable[[], T_Result],
        cron: typing.Callable[[], T_Result],
        system_event: typing.Callable[[], T_Result],
        other_task: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TaskTriggerType.MANUAL:
            return manual()
        if self is TaskTriggerType.FILESYSTEM_CHANGE:
            return filesystem_change()
        if self is TaskTriggerType.CRON:
            return cron()
        if self is TaskTriggerType.SYSTEM_EVENT:
            return system_event()
        if self is TaskTriggerType.OTHER_TASK:
            return other_task()
