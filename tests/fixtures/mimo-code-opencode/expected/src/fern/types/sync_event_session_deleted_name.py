

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEventSessionDeletedName(enum.StrEnum):
    SESSION_DELETED1 = "session.deleted.1"

    def visit(self, session_deleted1: typing.Callable[[], T_Result]) -> T_Result:
        if self is SyncEventSessionDeletedName.SESSION_DELETED1:
            return session_deleted1()
