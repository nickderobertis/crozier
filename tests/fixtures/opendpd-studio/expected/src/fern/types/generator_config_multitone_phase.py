

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeneratorConfigMultitonePhase(enum.StrEnum):
    RANDOM = "random"
    COHERENT = "coherent"
    SCHROEDER = "schroeder"

    def visit(
        self,
        random: typing.Callable[[], T_Result],
        coherent: typing.Callable[[], T_Result],
        schroeder: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeneratorConfigMultitonePhase.RANDOM:
            return random()
        if self is GeneratorConfigMultitonePhase.COHERENT:
            return coherent()
        if self is GeneratorConfigMultitonePhase.SCHROEDER:
            return schroeder()
