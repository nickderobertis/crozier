

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValetudoMapSnapshotMapEntitiesItemZeroType(enum.StrEnum):
    CHARGER_LOCATION = "charger_location"
    ROBOT_POSITION = "robot_position"
    GO_TO_TARGET = "go_to_target"

    def visit(
        self,
        charger_location: typing.Callable[[], T_Result],
        robot_position: typing.Callable[[], T_Result],
        go_to_target: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ValetudoMapSnapshotMapEntitiesItemZeroType.CHARGER_LOCATION:
            return charger_location()
        if self is ValetudoMapSnapshotMapEntitiesItemZeroType.ROBOT_POSITION:
            return robot_position()
        if self is ValetudoMapSnapshotMapEntitiesItemZeroType.GO_TO_TARGET:
            return go_to_target()
