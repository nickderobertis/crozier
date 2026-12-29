

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEventMessagePartRemovedAggregateId(enum.StrEnum):
    SESSION_ID = "sessionID"

    def visit(self, session_id: typing.Callable[[], T_Result]) -> T_Result:
        if self is SyncEventMessagePartRemovedAggregateId.SESSION_ID:
            return session_id()
