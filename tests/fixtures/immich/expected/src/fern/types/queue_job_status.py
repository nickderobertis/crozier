

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QueueJobStatus(enum.StrEnum):
    """
    Queue job status
    """

    ACTIVE = "active"
    FAILED = "failed"
    COMPLETED = "completed"
    DELAYED = "delayed"
    WAITING = "waiting"
    PAUSED = "paused"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        delayed: typing.Callable[[], T_Result],
        waiting: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QueueJobStatus.ACTIVE:
            return active()
        if self is QueueJobStatus.FAILED:
            return failed()
        if self is QueueJobStatus.COMPLETED:
            return completed()
        if self is QueueJobStatus.DELAYED:
            return delayed()
        if self is QueueJobStatus.WAITING:
            return waiting()
        if self is QueueJobStatus.PAUSED:
            return paused()
