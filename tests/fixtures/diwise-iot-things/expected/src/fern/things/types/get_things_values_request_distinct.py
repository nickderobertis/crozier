

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetThingsValuesRequestDistinct(enum.StrEnum):
    V = "v"
    VB = "vb"

    def visit(self, v: typing.Callable[[], T_Result], vb: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetThingsValuesRequestDistinct.V:
            return v()
        if self is GetThingsValuesRequestDistinct.VB:
            return vb()
