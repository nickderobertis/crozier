

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateMessageDirection(enum.StrEnum):
    """
    Direction: OUTBOUND = caseworker → applicant, INBOUND = applicant → caseworker
    """

    INBOUND = "INBOUND"
    OUTBOUND = "OUTBOUND"

    def visit(self, inbound: typing.Callable[[], T_Result], outbound: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateMessageDirection.INBOUND:
            return inbound()
        if self is CreateMessageDirection.OUTBOUND:
            return outbound()
