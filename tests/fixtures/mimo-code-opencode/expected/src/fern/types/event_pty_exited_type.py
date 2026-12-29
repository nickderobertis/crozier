

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventPtyExitedType(enum.StrEnum):
    PTY_EXITED = "pty.exited"

    def visit(self, pty_exited: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventPtyExitedType.PTY_EXITED:
            return pty_exited()
