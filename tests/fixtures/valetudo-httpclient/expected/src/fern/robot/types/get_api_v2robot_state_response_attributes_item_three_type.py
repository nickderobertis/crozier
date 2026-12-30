

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2RobotStateResponseAttributesItemThreeType(enum.StrEnum):
    FAN_SPEED = "fan_speed"
    WATER_GRADE = "water_grade"
    OPERATION_MODE = "operation_mode"

    def visit(
        self,
        fan_speed: typing.Callable[[], T_Result],
        water_grade: typing.Callable[[], T_Result],
        operation_mode: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV2RobotStateResponseAttributesItemThreeType.FAN_SPEED:
            return fan_speed()
        if self is GetApiV2RobotStateResponseAttributesItemThreeType.WATER_GRADE:
            return water_grade()
        if self is GetApiV2RobotStateResponseAttributesItemThreeType.OPERATION_MODE:
            return operation_mode()
