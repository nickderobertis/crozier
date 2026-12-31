

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2RobotStateResponseMapLayersItemType(enum.StrEnum):
    FLOOR = "floor"
    WALL = "wall"
    SEGMENT = "segment"

    def visit(
        self,
        floor: typing.Callable[[], T_Result],
        wall: typing.Callable[[], T_Result],
        segment: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV2RobotStateResponseMapLayersItemType.FLOOR:
            return floor()
        if self is GetApiV2RobotStateResponseMapLayersItemType.WALL:
            return wall()
        if self is GetApiV2RobotStateResponseMapLayersItemType.SEGMENT:
            return segment()
