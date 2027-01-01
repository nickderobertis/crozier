

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Statuses(enum.StrEnum):
    NOT_STARTED = "NOT_STARTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"

    def visit(
        self,
        not_started: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Statuses.NOT_STARTED:
            return not_started()
        if self is Statuses.IN_PROGRESS:
            return in_progress()
        if self is Statuses.COMPLETED:
            return completed()
