

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReferralStatus(enum.StrEnum):
    """
    Status
    """

    SENT = "SENT"
    RESPONDED = "RESPONDED"

    def visit(self, sent: typing.Callable[[], T_Result], responded: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReferralStatus.SENT:
            return sent()
        if self is ReferralStatus.RESPONDED:
            return responded()
