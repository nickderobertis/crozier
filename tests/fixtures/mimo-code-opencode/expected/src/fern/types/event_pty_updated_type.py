

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventPtyUpdatedType(enum.StrEnum):
    PTY_UPDATED = "pty.updated"

    def visit(self, pty_updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventPtyUpdatedType.PTY_UPDATED:
            return pty_updated()
