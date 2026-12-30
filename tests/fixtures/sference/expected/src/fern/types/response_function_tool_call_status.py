

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResponseFunctionToolCallStatus(enum.StrEnum):
    COMPLETED = "completed"
    IN_PROGRESS = "in_progress"
    INCOMPLETE = "incomplete"

    def visit(
        self,
        completed: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        incomplete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResponseFunctionToolCallStatus.COMPLETED:
            return completed()
        if self is ResponseFunctionToolCallStatus.IN_PROGRESS:
            return in_progress()
        if self is ResponseFunctionToolCallStatus.INCOMPLETE:
            return incomplete()
