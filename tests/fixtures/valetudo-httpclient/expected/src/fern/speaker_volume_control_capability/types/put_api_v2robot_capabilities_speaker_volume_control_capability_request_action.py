

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2RobotCapabilitiesSpeakerVolumeControlCapabilityRequestAction(enum.StrEnum):
    SET_VOLUME = "set_volume"

    def visit(self, set_volume: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutApiV2RobotCapabilitiesSpeakerVolumeControlCapabilityRequestAction.SET_VOLUME:
            return set_volume()
