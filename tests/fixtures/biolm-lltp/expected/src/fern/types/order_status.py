

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrderStatus(enum.StrEnum):
    """
    Derived order status
    """

    SUBMITTED = "SUBMITTED"
    ACTIVE = "ACTIVE"
    BLOCKED = "BLOCKED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"

    def visit(
        self,
        submitted: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OrderStatus.SUBMITTED:
            return submitted()
        if self is OrderStatus.ACTIVE:
            return active()
        if self is OrderStatus.BLOCKED:
            return blocked()
        if self is OrderStatus.IN_PROGRESS:
            return in_progress()
        if self is OrderStatus.COMPLETED:
            return completed()
        if self is OrderStatus.FAILED:
            return failed()
        if self is OrderStatus.CANCELLED:
            return cancelled()
