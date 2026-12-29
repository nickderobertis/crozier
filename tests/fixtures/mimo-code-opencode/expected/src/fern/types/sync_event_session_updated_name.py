

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEventSessionUpdatedName(enum.StrEnum):
    SESSION_UPDATED2 = "session.updated.2"

    def visit(self, session_updated2: typing.Callable[[], T_Result]) -> T_Result:
        if self is SyncEventSessionUpdatedName.SESSION_UPDATED2:
            return session_updated2()
