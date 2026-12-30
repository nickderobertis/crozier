

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OwnerTaskNotification(enum.StrEnum):
    NEVER = "NEVER"
    WHEN_FINISHED = "WHEN_FINISHED"
    WHEN_FINISHED_FAILED = "WHEN_FINISHED_FAILED"

    def visit(
        self,
        never: typing.Callable[[], T_Result],
        when_finished: typing.Callable[[], T_Result],
        when_finished_failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OwnerTaskNotification.NEVER:
            return never()
        if self is OwnerTaskNotification.WHEN_FINISHED:
            return when_finished()
        if self is OwnerTaskNotification.WHEN_FINISHED_FAILED:
            return when_finished_failed()
