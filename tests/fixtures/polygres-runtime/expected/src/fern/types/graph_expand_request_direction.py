

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GraphExpandRequestDirection(enum.StrEnum):
    OUT = "out"
    IN = "in"
    ANY = "any"
    BOTH = "both"

    def visit(
        self,
        out: typing.Callable[[], T_Result],
        in_: typing.Callable[[], T_Result],
        any: typing.Callable[[], T_Result],
        both: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GraphExpandRequestDirection.OUT:
            return out()
        if self is GraphExpandRequestDirection.IN:
            return in_()
        if self is GraphExpandRequestDirection.ANY:
            return any()
        if self is GraphExpandRequestDirection.BOTH:
            return both()
