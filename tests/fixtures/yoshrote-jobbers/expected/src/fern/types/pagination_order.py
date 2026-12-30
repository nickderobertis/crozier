

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PaginationOrder(enum.StrEnum):
    """
    Supported fields to order task list by.
    """

    SUBMITTED_AT = "submitted_at"
    TASK_ID = "task_id"

    def visit(self, submitted_at: typing.Callable[[], T_Result], task_id: typing.Callable[[], T_Result]) -> T_Result:
        if self is PaginationOrder.SUBMITTED_AT:
            return submitted_at()
        if self is PaginationOrder.TASK_ID:
            return task_id()
