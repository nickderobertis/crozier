

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ZoneType(enum.StrEnum):
    WX_ZONE = "wx:Zone"

    def visit(self, wx_zone: typing.Callable[[], T_Result]) -> T_Result:
        if self is ZoneType.WX_ZONE:
            return wx_zone()
