

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RemoveFederateGroupRequestDirection(enum.StrEnum):
    INBOUND = "INBOUND"
    OUTBOUND = "OUTBOUND"
    BOTH = "BOTH"

    def visit(
        self,
        inbound: typing.Callable[[], T_Result],
        outbound: typing.Callable[[], T_Result],
        both: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RemoveFederateGroupRequestDirection.INBOUND:
            return inbound()
        if self is RemoveFederateGroupRequestDirection.OUTBOUND:
            return outbound()
        if self is RemoveFederateGroupRequestDirection.BOTH:
            return both()
