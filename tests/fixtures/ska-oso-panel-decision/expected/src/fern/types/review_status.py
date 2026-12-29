

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReviewStatus(enum.StrEnum):
    IN_PROGRESS = "In Progress"
    REVIEWED = "Reviewed"
    TO_DO = "To Do"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        reviewed: typing.Callable[[], T_Result],
        to_do: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReviewStatus.IN_PROGRESS:
            return in_progress()
        if self is ReviewStatus.REVIEWED:
            return reviewed()
        if self is ReviewStatus.TO_DO:
            return to_do()
