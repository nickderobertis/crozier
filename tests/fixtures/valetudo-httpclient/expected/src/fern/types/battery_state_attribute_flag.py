

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatteryStateAttributeFlag(enum.StrEnum):
    NONE = "none"
    CHARGING = "charging"
    DISCHARGING = "discharging"
    CHARGED = "charged"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        charging: typing.Callable[[], T_Result],
        discharging: typing.Callable[[], T_Result],
        charged: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BatteryStateAttributeFlag.NONE:
            return none()
        if self is BatteryStateAttributeFlag.CHARGING:
            return charging()
        if self is BatteryStateAttributeFlag.DISCHARGING:
            return discharging()
        if self is BatteryStateAttributeFlag.CHARGED:
            return charged()
