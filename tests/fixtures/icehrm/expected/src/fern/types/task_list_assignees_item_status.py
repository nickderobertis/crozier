

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskListAssigneesItemStatus(enum.StrEnum):
    PENDING = "Pending"
    COMPLETED = "Completed"

    def visit(self, pending: typing.Callable[[], T_Result], completed: typing.Callable[[], T_Result]) -> T_Result:
        if self is TaskListAssigneesItemStatus.PENDING:
            return pending()
        if self is TaskListAssigneesItemStatus.COMPLETED:
            return completed()
