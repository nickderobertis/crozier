

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PanelReviewStatus(enum.StrEnum):
    IN_PROGRESS = "In Progress"
    DECIDED = "Decided"
    TO_DO = "To Do"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        decided: typing.Callable[[], T_Result],
        to_do: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PanelReviewStatus.IN_PROGRESS:
            return in_progress()
        if self is PanelReviewStatus.DECIDED:
            return decided()
        if self is PanelReviewStatus.TO_DO:
            return to_do()
