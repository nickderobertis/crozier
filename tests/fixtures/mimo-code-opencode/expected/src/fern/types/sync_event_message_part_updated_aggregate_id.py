

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEventMessagePartUpdatedAggregateId(enum.StrEnum):
    SESSION_ID = "sessionID"

    def visit(self, session_id: typing.Callable[[], T_Result]) -> T_Result:
        if self is SyncEventMessagePartUpdatedAggregateId.SESSION_ID:
            return session_id()
