

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HostItemDirection(enum.StrEnum):
    IN = "in"
    OUT = "out"

    def visit(self, in_: typing.Callable[[], T_Result], out: typing.Callable[[], T_Result]) -> T_Result:
        if self is HostItemDirection.IN:
            return in_()
        if self is HostItemDirection.OUT:
            return out()
