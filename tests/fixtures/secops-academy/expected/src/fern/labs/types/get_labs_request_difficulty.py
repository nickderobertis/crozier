

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetLabsRequestDifficulty(enum.StrEnum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"

    def visit(
        self,
        beginner: typing.Callable[[], T_Result],
        intermediate: typing.Callable[[], T_Result],
        advanced: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetLabsRequestDifficulty.BEGINNER:
            return beginner()
        if self is GetLabsRequestDifficulty.INTERMEDIATE:
            return intermediate()
        if self is GetLabsRequestDifficulty.ADVANCED:
            return advanced()
