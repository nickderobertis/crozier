

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeResponseStatusDetailsType(enum.StrEnum):
    """
    The type of error that caused the response to fail, corresponding
    with the `status` field (`completed`, `cancelled`, `incomplete`,
    `failed`).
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
        if self is RealtimeResponseStatusDetailsType.COMPLETED:
            return completed()
        if self is RealtimeResponseStatusDetailsType.CANCELLED:
            return cancelled()
        if self is RealtimeResponseStatusDetailsType.FAILED:
            return failed()
        if self is RealtimeResponseStatusDetailsType.INCOMPLETE:
            return incomplete()
