

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2RobotStateMapSseResponseEntitiesItemThreeType(enum.StrEnum):
    ACTIVE_ZONE = "active_zone"
    NO_GO_AREA = "no_go_area"
    NO_MOP_AREA = "no_mop_area"

    def visit(
        self,
        active_zone: typing.Callable[[], T_Result],
        no_go_area: typing.Callable[[], T_Result],
        no_mop_area: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV2RobotStateMapSseResponseEntitiesItemThreeType.ACTIVE_ZONE:
            return active_zone()
        if self is GetApiV2RobotStateMapSseResponseEntitiesItemThreeType.NO_GO_AREA:
            return no_go_area()
        if self is GetApiV2RobotStateMapSseResponseEntitiesItemThreeType.NO_MOP_AREA:
            return no_mop_area()
