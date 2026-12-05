

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PointType(enum.StrEnum):
    WX_POINT = "wx:Point"

    def visit(self, wx_point: typing.Callable[[], T_Result]) -> T_Result:
        if self is PointType.WX_POINT:
            return wx_point()
