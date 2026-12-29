

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LabSummaryDifficulty(enum.StrEnum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"

    def visit(
        self,
        beginner: typing.Callable[[], T_Result],
        intermediate: typing.Callable[[], T_Result],
        advanced: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LabSummaryDifficulty.BEGINNER:
            return beginner()
        if self is LabSummaryDifficulty.INTERMEDIATE:
            return intermediate()
        if self is LabSummaryDifficulty.ADVANCED:
            return advanced()
