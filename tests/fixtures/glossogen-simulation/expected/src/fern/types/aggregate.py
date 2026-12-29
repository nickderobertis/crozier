

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Aggregate(enum.StrEnum):
    """
    How the values in one group are reduced to a single number.
    """

    MEAN = "mean"
    MEDIAN = "median"
    SUM = "sum"
    COUNT = "count"
    MIN = "min"
    MAX = "max"
    STDDEV = "stddev"
    SEM = "sem"

    def visit(
        self,
        mean: typing.Callable[[], T_Result],
        median: typing.Callable[[], T_Result],
        sum: typing.Callable[[], T_Result],
        count: typing.Callable[[], T_Result],
        min: typing.Callable[[], T_Result],
        max: typing.Callable[[], T_Result],
        stddev: typing.Callable[[], T_Result],
        sem: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Aggregate.MEAN:
            return mean()
        if self is Aggregate.MEDIAN:
            return median()
        if self is Aggregate.SUM:
            return sum()
        if self is Aggregate.COUNT:
            return count()
        if self is Aggregate.MIN:
            return min()
        if self is Aggregate.MAX:
            return max()
        if self is Aggregate.STDDEV:
            return stddev()
        if self is Aggregate.SEM:
            return sem()
