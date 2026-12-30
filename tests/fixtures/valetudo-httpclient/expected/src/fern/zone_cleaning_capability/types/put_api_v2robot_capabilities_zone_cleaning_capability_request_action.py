

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction(enum.StrEnum):
    CLEAN = "clean"

    def visit(self, clean: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction.CLEAN:
            return clean()
