

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class LabUpdateRequestDifficulty(enum.StrEnum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"

    def visit(
        self,
        beginner: typing.Callable[[], T_Result],
        intermediate: typing.Callable[[], T_Result],
        advanced: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LabUpdateRequestDifficulty.BEGINNER:
            return beginner()
        if self is LabUpdateRequestDifficulty.INTERMEDIATE:
            return intermediate()
        if self is LabUpdateRequestDifficulty.ADVANCED:
            return advanced()
