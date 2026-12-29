

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FigureSpecVersion(enum.StrEnum):
    FIGURE_V1 = "figure-v1"
    FIGURE_V2 = "figure-v2"

    def visit(self, figure_v1: typing.Callable[[], T_Result], figure_v2: typing.Callable[[], T_Result]) -> T_Result:
        if self is FigureSpecVersion.FIGURE_V1:
            return figure_v1()
        if self is FigureSpecVersion.FIGURE_V2:
            return figure_v2()
