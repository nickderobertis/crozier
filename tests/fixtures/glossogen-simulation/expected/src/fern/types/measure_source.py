

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MeasureSource(enum.StrEnum):
    """
    Where a measure's numbers come from.
    """

    METRIC = "metric"
    RUN_COLUMN = "run_column"

    def visit(self, metric: typing.Callable[[], T_Result], run_column: typing.Callable[[], T_Result]) -> T_Result:
        if self is MeasureSource.METRIC:
            return metric()
        if self is MeasureSource.RUN_COLUMN:
            return run_column()
