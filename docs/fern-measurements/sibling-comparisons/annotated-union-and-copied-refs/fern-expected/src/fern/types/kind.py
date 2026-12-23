

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Kind(enum.StrEnum):
    RASTER = "raster"
    GRID = "grid"

    def visit(self, raster: typing.Callable[[], T_Result], grid: typing.Callable[[], T_Result]) -> T_Result:
        if self is Kind.RASTER:
            return raster()
        if self is Kind.GRID:
            return grid()
