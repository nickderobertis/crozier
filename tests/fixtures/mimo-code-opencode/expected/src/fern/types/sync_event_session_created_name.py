

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEventSessionCreatedName(enum.StrEnum):
    SESSION_CREATED1 = "session.created.1"

    def visit(self, session_created1: typing.Callable[[], T_Result]) -> T_Result:
        if self is SyncEventSessionCreatedName.SESSION_CREATED1:
            return session_created1()
