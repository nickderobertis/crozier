

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GrantSignalKind(enum.StrEnum):
    HEARTBEAT = "heartbeat"
    GRANT_ENDED = "grant_ended"

    def visit(self, heartbeat: typing.Callable[[], T_Result], grant_ended: typing.Callable[[], T_Result]) -> T_Result:
        if self is GrantSignalKind.HEARTBEAT:
            return heartbeat()
        if self is GrantSignalKind.GRANT_ENDED:
            return grant_ended()
