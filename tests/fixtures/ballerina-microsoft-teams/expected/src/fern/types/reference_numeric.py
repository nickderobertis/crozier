

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReferenceNumeric(enum.StrEnum):
    INF = "-INF"
    NA_N = "NaN"

    def visit(self, inf: typing.Callable[[], T_Result], na_n: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReferenceNumeric.INF:
            return inf()
        if self is ReferenceNumeric.NA_N:
            return na_n()
