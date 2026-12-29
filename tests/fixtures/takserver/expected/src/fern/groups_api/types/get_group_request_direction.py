

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetGroupRequestDirection(enum.StrEnum):
    IN = "IN"
    OUT = "OUT"

    def visit(self, in_: typing.Callable[[], T_Result], out: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetGroupRequestDirection.IN:
            return in_()
        if self is GetGroupRequestDirection.OUT:
            return out()
