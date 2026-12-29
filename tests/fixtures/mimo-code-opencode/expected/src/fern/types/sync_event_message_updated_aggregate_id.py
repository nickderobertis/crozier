

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEventMessageUpdatedAggregateId(enum.StrEnum):
    SESSION_ID = "sessionID"

    def visit(self, session_id: typing.Callable[[], T_Result]) -> T_Result:
        if self is SyncEventMessageUpdatedAggregateId.SESSION_ID:
            return session_id()
