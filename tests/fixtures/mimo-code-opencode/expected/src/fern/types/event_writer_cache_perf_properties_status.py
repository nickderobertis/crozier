

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWriterCachePerfPropertiesStatus(enum.StrEnum):
    COMPLETED = "completed"
    FAILED = "failed"

    def visit(self, completed: typing.Callable[[], T_Result], failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventWriterCachePerfPropertiesStatus.COMPLETED:
            return completed()
        if self is EventWriterCachePerfPropertiesStatus.FAILED:
            return failed()
