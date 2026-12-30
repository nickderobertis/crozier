

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class TaskListCreateStatus(enum.StrEnum):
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
        if self is TaskListCreateStatus.DRAFT:
            return draft()
        if self is TaskListCreateStatus.OPEN:
            return open()
        if self is TaskListCreateStatus.ON_HOLD:
            return on_hold()
        if self is TaskListCreateStatus.COMPLETED:
            return completed()
