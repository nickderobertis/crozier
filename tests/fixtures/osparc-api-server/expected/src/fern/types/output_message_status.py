

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OutputMessageStatus(enum.StrEnum):
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    INCOMPLETE = "incomplete"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        incomplete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OutputMessageStatus.IN_PROGRESS:
            return in_progress()
        if self is OutputMessageStatus.COMPLETED:
            return completed()
        if self is OutputMessageStatus.INCOMPLETE:
            return incomplete()
