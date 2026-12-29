

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MxType(enum.StrEnum):
    MX = "MX"

    def visit(self, mx: typing.Callable[[], T_Result]) -> T_Result:
        if self is MxType.MX:
            return mx()
