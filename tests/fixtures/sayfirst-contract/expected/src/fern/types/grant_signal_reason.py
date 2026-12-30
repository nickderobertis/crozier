

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GrantSignalReason(enum.StrEnum):
    POLICY_VERSION_CHANGED = "policy_version_changed"
    EXPIRED = "expired"
    DAEMON_STOPPING = "daemon_stopping"

    def visit(
        self,
        policy_version_changed: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        daemon_stopping: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GrantSignalReason.POLICY_VERSION_CHANGED:
            return policy_version_changed()
        if self is GrantSignalReason.EXPIRED:
            return expired()
        if self is GrantSignalReason.DAEMON_STOPPING:
            return daemon_stopping()
