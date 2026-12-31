

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2RobotStateMapResponseEntitiesItemOneType(enum.StrEnum):
    VIRTUAL_WALL = "virtual_wall"

    def visit(self, virtual_wall: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiV2RobotStateMapResponseEntitiesItemOneType.VIRTUAL_WALL:
            return virtual_wall()
