

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NotificationV1NotificationState(enum.StrEnum):
    """
    The state of the notification (e.g., unread or read).
    """

    STATE_UNSPECIFIED = "STATE_UNSPECIFIED"
    UNREAD = "UNREAD"
    READ = "READ"

    def visit(
        self,
        state_unspecified: typing.Callable[[], T_Result],
        unread: typing.Callable[[], T_Result],
        read: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NotificationV1NotificationState.STATE_UNSPECIFIED:
            return state_unspecified()
        if self is NotificationV1NotificationState.UNREAD:
            return unread()
        if self is NotificationV1NotificationState.READ:
            return read()
