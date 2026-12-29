

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionDeletedType(enum.StrEnum):
    SESSION_DELETED = "session.deleted"

    def visit(self, session_deleted: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventSessionDeletedType.SESSION_DELETED:
            return session_deleted()
