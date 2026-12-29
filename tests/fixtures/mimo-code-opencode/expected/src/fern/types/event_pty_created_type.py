

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventPtyCreatedType(enum.StrEnum):
    PTY_CREATED = "pty.created"

    def visit(self, pty_created: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventPtyCreatedType.PTY_CREATED:
            return pty_created()
