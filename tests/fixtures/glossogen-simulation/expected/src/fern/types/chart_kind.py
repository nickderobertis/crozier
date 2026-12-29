

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChartKind(enum.StrEnum):
    """
    How one chart draws its result.
    """

    BAR = "bar"
    LINE = "line"
    SCATTER = "scatter"
    HEATMAP = "heatmap"
    TABLE = "table"

    def visit(
        self,
        bar: typing.Callable[[], T_Result],
        line: typing.Callable[[], T_Result],
        scatter: typing.Callable[[], T_Result],
        heatmap: typing.Callable[[], T_Result],
        table: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChartKind.BAR:
            return bar()
        if self is ChartKind.LINE:
            return line()
        if self is ChartKind.SCATTER:
            return scatter()
        if self is ChartKind.HEATMAP:
            return heatmap()
        if self is ChartKind.TABLE:
            return table()
