

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeDebtorIndicatorsDeviceInformationMotionSensorsStatus(enum.StrEnum):
    IN_MOTION = "InMotion"
    STATIONARY = "Stationary"

    def visit(self, in_motion: typing.Callable[[], T_Result], stationary: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeDebtorIndicatorsDeviceInformationMotionSensorsStatus.IN_MOTION:
            return in_motion()
        if self is AeDebtorIndicatorsDeviceInformationMotionSensorsStatus.STATIONARY:
            return stationary()
