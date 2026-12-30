

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodocOrdinalImplicit(enum.StrEnum):
    UNKNOWN_IMPLICIT = "UNKNOWN_IMPLICIT"
    IMPLICIT = "IMPLICIT"
    EXPLICIT = "EXPLICIT"

    def visit(
        self,
        unknown_implicit: typing.Callable[[], T_Result],
        implicit: typing.Callable[[], T_Result],
        explicit: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoodocOrdinalImplicit.UNKNOWN_IMPLICIT:
            return unknown_implicit()
        if self is GoodocOrdinalImplicit.IMPLICIT:
            return implicit()
        if self is GoodocOrdinalImplicit.EXPLICIT:
            return explicit()
