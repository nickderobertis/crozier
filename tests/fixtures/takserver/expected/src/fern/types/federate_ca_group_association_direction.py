

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FederateCaGroupAssociationDirection(enum.StrEnum):
    INBOUND = "INBOUND"
    OUTBOUND = "OUTBOUND"
    BOTH = "BOTH"

    def visit(
        self,
        inbound: typing.Callable[[], T_Result],
        outbound: typing.Callable[[], T_Result],
        both: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FederateCaGroupAssociationDirection.INBOUND:
            return inbound()
        if self is FederateCaGroupAssociationDirection.OUTBOUND:
            return outbound()
        if self is FederateCaGroupAssociationDirection.BOTH:
            return both()
