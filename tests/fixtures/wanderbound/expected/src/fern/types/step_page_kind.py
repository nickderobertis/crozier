

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StepPageKind(enum.StrEnum):
    GRID = "grid"
    PANORAMA_SPREAD = "panorama_spread"

    def visit(self, grid: typing.Callable[[], T_Result], panorama_spread: typing.Callable[[], T_Result]) -> T_Result:
        if self is StepPageKind.GRID:
            return grid()
        if self is StepPageKind.PANORAMA_SPREAD:
            return panorama_spread()
