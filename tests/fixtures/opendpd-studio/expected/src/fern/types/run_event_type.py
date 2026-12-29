

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunEventType(enum.StrEnum):
    STATUS = "status"
    PROGRESS = "progress"
    METRIC = "metric"
    LOG = "log"
    ARTIFACT = "artifact"
    CHECKPOINT = "checkpoint"
    HEARTBEAT = "heartbeat"
    ERROR = "error"

    def visit(
        self,
        status: typing.Callable[[], T_Result],
        progress: typing.Callable[[], T_Result],
        metric: typing.Callable[[], T_Result],
        log: typing.Callable[[], T_Result],
        artifact: typing.Callable[[], T_Result],
        checkpoint: typing.Callable[[], T_Result],
        heartbeat: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RunEventType.STATUS:
            return status()
        if self is RunEventType.PROGRESS:
            return progress()
        if self is RunEventType.METRIC:
            return metric()
        if self is RunEventType.LOG:
            return log()
        if self is RunEventType.ARTIFACT:
            return artifact()
        if self is RunEventType.CHECKPOINT:
            return checkpoint()
        if self is RunEventType.HEARTBEAT:
            return heartbeat()
        if self is RunEventType.ERROR:
            return error()
