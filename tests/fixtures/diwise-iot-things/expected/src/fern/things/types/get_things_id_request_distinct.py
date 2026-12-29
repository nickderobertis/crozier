

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetThingsIdRequestDistinct(enum.StrEnum):
    V = "v"
    VB = "vb"

    def visit(self, v: typing.Callable[[], T_Result], vb: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetThingsIdRequestDistinct.V:
            return v()
        if self is GetThingsIdRequestDistinct.VB:
            return vb()
