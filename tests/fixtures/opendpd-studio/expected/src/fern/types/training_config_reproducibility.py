

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrainingConfigReproducibility(enum.StrEnum):
    SOFT = "soft"
    HARD = "hard"

    def visit(self, soft: typing.Callable[[], T_Result], hard: typing.Callable[[], T_Result]) -> T_Result:
        if self is TrainingConfigReproducibility.SOFT:
            return soft()
        if self is TrainingConfigReproducibility.HARD:
            return hard()
