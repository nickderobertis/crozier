

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2RobotStateAttributesResponseItemOneFlag(enum.StrEnum):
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
        if self is GetApiV2RobotStateAttributesResponseItemOneFlag.NONE:
            return none()
        if self is GetApiV2RobotStateAttributesResponseItemOneFlag.CHARGING:
            return charging()
        if self is GetApiV2RobotStateAttributesResponseItemOneFlag.DISCHARGING:
            return discharging()
        if self is GetApiV2RobotStateAttributesResponseItemOneFlag.CHARGED:
            return charged()
