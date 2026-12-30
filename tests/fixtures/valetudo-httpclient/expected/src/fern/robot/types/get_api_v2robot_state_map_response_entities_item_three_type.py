

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2RobotStateMapResponseEntitiesItemThreeType(enum.StrEnum):
    ACTIVE_ZONE = "active_zone"
    NO_GO_AREA = "no_go_area"
    NO_MOP_AREA = "no_mop_area"

    def visit(
        self,
        active_zone: typing.Callable[[], T_Result],
        no_go_area: typing.Callable[[], T_Result],
        no_mop_area: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV2RobotStateMapResponseEntitiesItemThreeType.ACTIVE_ZONE:
            return active_zone()
        if self is GetApiV2RobotStateMapResponseEntitiesItemThreeType.NO_GO_AREA:
            return no_go_area()
        if self is GetApiV2RobotStateMapResponseEntitiesItemThreeType.NO_MOP_AREA:
            return no_mop_area()
