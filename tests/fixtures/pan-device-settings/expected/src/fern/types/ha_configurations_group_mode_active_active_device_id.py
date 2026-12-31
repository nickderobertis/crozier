

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HaConfigurationsGroupModeActiveActiveDeviceId(enum.StrEnum):
    """
    Device ID in HA pair (0 or 1)
    """

    ZERO = "0"
    ONE = "1"

    def visit(self, zero: typing.Callable[[], T_Result], one: typing.Callable[[], T_Result]) -> T_Result:
        if self is HaConfigurationsGroupModeActiveActiveDeviceId.ZERO:
            return zero()
        if self is HaConfigurationsGroupModeActiveActiveDeviceId.ONE:
            return one()
