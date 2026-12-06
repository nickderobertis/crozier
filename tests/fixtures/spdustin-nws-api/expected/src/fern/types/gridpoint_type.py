

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GridpointType(enum.StrEnum):
    WX_GRIDPOINT = "wx:Gridpoint"

    def visit(self, wx_gridpoint: typing.Callable[[], T_Result]) -> T_Result:
        if self is GridpointType.WX_GRIDPOINT:
            return wx_gridpoint()
