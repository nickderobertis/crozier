

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TicketStatus(enum.StrEnum):
    UNVERIFIED = "unverified"
    VERIFIED = "verified"
    EXPIRED = "expired"

    def visit(
        self,
        unverified: typing.Callable[[], T_Result],
        verified: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TicketStatus.UNVERIFIED:
            return unverified()
        if self is TicketStatus.VERIFIED:
            return verified()
        if self is TicketStatus.EXPIRED:
            return expired()
