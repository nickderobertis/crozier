

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ShareReason(enum.StrEnum):
    """
    Why a suspended link's read is refused.
    """

    SHARING_OFF = "sharing_off"
    AUDIENCE_NARROWED = "audience_narrowed"
    SESSION_UNREACHABLE = "session_unreachable"

    def visit(
        self,
        sharing_off: typing.Callable[[], T_Result],
        audience_narrowed: typing.Callable[[], T_Result],
        session_unreachable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ShareReason.SHARING_OFF:
            return sharing_off()
        if self is ShareReason.AUDIENCE_NARROWED:
            return audience_narrowed()
        if self is ShareReason.SESSION_UNREACHABLE:
            return session_unreachable()
