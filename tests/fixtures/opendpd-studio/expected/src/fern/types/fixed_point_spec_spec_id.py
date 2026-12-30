

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FixedPointSpecSpecId(enum.StrEnum):
    FIXED_POINT_V1 = "fixed-point-v1"

    def visit(self, fixed_point_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is FixedPointSpecSpecId.FIXED_POINT_V1:
            return fixed_point_v1()
