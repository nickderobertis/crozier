

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LayerKind(enum.StrEnum):
    RASTER = "raster"
    GRID = "grid"

    def visit(self, raster: typing.Callable[[], T_Result], grid: typing.Callable[[], T_Result]) -> T_Result:
        if self is LayerKind.RASTER:
            return raster()
        if self is LayerKind.GRID:
            return grid()
