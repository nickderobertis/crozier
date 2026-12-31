

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReadyResponseStatus(enum.StrEnum):
    READY = "ready"
    NOT_READY = "not_ready"

    def visit(self, ready: typing.Callable[[], T_Result], not_ready: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReadyResponseStatus.READY:
            return ready()
        if self is ReadyResponseStatus.NOT_READY:
            return not_ready()
