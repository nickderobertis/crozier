

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2RobotStateMapResponseLayersItemType(enum.StrEnum):
    FLOOR = "floor"
    WALL = "wall"
    SEGMENT = "segment"

    def visit(
        self,
        floor: typing.Callable[[], T_Result],
        wall: typing.Callable[[], T_Result],
        segment: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV2RobotStateMapResponseLayersItemType.FLOOR:
            return floor()
        if self is GetApiV2RobotStateMapResponseLayersItemType.WALL:
            return wall()
        if self is GetApiV2RobotStateMapResponseLayersItemType.SEGMENT:
            return segment()
