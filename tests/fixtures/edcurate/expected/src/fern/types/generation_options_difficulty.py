

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GenerationOptionsDifficulty(enum.StrEnum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"

    def visit(
        self,
        easy: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        hard: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GenerationOptionsDifficulty.EASY:
            return easy()
        if self is GenerationOptionsDifficulty.MEDIUM:
            return medium()
        if self is GenerationOptionsDifficulty.HARD:
            return hard()
