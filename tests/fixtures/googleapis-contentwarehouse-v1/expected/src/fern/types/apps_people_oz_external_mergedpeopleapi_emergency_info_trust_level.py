

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiEmergencyInfoTrustLevel(enum.StrEnum):
    TRUST_LEVEL_UNSPECIFIED = "TRUST_LEVEL_UNSPECIFIED"
    TRUST_LEVEL_EMERGENCY_CONTACT = "TRUST_LEVEL_EMERGENCY_CONTACT"

    def visit(
        self,
        trust_level_unspecified: typing.Callable[[], T_Result],
        trust_level_emergency_contact: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiEmergencyInfoTrustLevel.TRUST_LEVEL_UNSPECIFIED:
            return trust_level_unspecified()
        if self is AppsPeopleOzExternalMergedpeopleapiEmergencyInfoTrustLevel.TRUST_LEVEL_EMERGENCY_CONTACT:
            return trust_level_emergency_contact()
