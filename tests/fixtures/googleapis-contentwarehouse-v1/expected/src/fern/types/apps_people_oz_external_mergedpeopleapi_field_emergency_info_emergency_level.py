

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiFieldEmergencyInfoEmergencyLevel(enum.StrEnum):
    EMERGENCY_LEVEL_UNSPECIFIED = "EMERGENCY_LEVEL_UNSPECIFIED"
    EMERGENCY_LEVEL_PRIMARY = "EMERGENCY_LEVEL_PRIMARY"

    def visit(
        self,
        emergency_level_unspecified: typing.Callable[[], T_Result],
        emergency_level_primary: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiFieldEmergencyInfoEmergencyLevel.EMERGENCY_LEVEL_UNSPECIFIED:
            return emergency_level_unspecified()
        if self is AppsPeopleOzExternalMergedpeopleapiFieldEmergencyInfoEmergencyLevel.EMERGENCY_LEVEL_PRIMARY:
            return emergency_level_primary()
