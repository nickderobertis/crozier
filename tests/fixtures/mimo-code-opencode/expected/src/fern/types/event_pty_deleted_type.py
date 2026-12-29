

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventPtyDeletedType(enum.StrEnum):
    PTY_DELETED = "pty.deleted"

    def visit(self, pty_deleted: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventPtyDeletedType.PTY_DELETED:
            return pty_deleted()
