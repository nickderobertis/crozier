

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingLocalEvChargingStationSpeedConstraintChargingSpeed(enum.StrEnum):
    UNKNOWN_CHARGING_SPEED = "UNKNOWN_CHARGING_SPEED"
    FAST_CHARGING_SPEED = "FAST_CHARGING_SPEED"
    VERY_FAST_CHARGING_SPEED = "VERY_FAST_CHARGING_SPEED"

    def visit(
        self,
        unknown_charging_speed: typing.Callable[[], T_Result],
        fast_charging_speed: typing.Callable[[], T_Result],
        very_fast_charging_speed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingLocalEvChargingStationSpeedConstraintChargingSpeed.UNKNOWN_CHARGING_SPEED:
            return unknown_charging_speed()
        if self is NlpSemanticParsingLocalEvChargingStationSpeedConstraintChargingSpeed.FAST_CHARGING_SPEED:
            return fast_charging_speed()
        if self is NlpSemanticParsingLocalEvChargingStationSpeedConstraintChargingSpeed.VERY_FAST_CHARGING_SPEED:
            return very_fast_charging_speed()
