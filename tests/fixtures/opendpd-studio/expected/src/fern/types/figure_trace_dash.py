

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FigureTraceDash(enum.StrEnum):
    SOLID = "solid"
    DASH = "dash"
    DOT = "dot"
    DASHDOT = "dashdot"
    LONGDASH = "longdash"

    def visit(
        self,
        solid: typing.Callable[[], T_Result],
        dash: typing.Callable[[], T_Result],
        dot: typing.Callable[[], T_Result],
        dashdot: typing.Callable[[], T_Result],
        longdash: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FigureTraceDash.SOLID:
            return solid()
        if self is FigureTraceDash.DASH:
            return dash()
        if self is FigureTraceDash.DOT:
            return dot()
        if self is FigureTraceDash.DASHDOT:
            return dashdot()
        if self is FigureTraceDash.LONGDASH:
            return longdash()
