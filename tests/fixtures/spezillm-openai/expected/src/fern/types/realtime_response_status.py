

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeResponseStatus(enum.StrEnum):
    """
    The final status of the response (`completed`, `cancelled`, `failed`, or
    `incomplete`).
    """

    COMPLETED = "completed"
    CANCELLED = "cancelled"
    FAILED = "failed"
    INCOMPLETE = "incomplete"

    def visit(
        self,
        completed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        incomplete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RealtimeResponseStatus.COMPLETED:
            return completed()
        if self is RealtimeResponseStatus.CANCELLED:
            return cancelled()
        if self is RealtimeResponseStatus.FAILED:
            return failed()
        if self is RealtimeResponseStatus.INCOMPLETE:
            return incomplete()
