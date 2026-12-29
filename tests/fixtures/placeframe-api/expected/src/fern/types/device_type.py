

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeviceType(enum.StrEnum):
    AR_FOUNDATION = "ARFoundation"
    ZED = "Zed"

    def visit(self, ar_foundation: typing.Callable[[], T_Result], zed: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeviceType.AR_FOUNDATION:
            return ar_foundation()
        if self is DeviceType.ZED:
            return zed()
