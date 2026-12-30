

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2RobotCapabilitiesLocateCapabilityRequestAction(enum.StrEnum):
    LOCATE = "locate"

    def visit(self, locate: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutApiV2RobotCapabilitiesLocateCapabilityRequestAction.LOCATE:
            return locate()
