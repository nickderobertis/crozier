

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class TaskListUpdateStatus(enum.StrEnum):
    DRAFT = "Draft"
    OPEN = "Open"
    ON_HOLD = "On-hold"
    COMPLETED = "Completed"

    def visit(
        self,
        draft: typing.Callable[[], T_Result],
        open: typing.Callable[[], T_Result],
        on_hold: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TaskListUpdateStatus.DRAFT:
            return draft()
        if self is TaskListUpdateStatus.OPEN:
            return open()
        if self is TaskListUpdateStatus.ON_HOLD:
            return on_hold()
        if self is TaskListUpdateStatus.COMPLETED:
            return completed()
