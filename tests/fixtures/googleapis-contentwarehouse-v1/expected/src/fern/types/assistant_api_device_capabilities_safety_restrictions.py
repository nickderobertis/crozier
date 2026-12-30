

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiDeviceCapabilitiesSafetyRestrictions(enum.StrEnum):
    """
    Indicates if the client has safety related restriction.
    """

    DEFAULT_NO_SAFETY_RESTRICTION = "DEFAULT_NO_SAFETY_RESTRICTION"
    DISTRACTION_SAFETY_RESTRICTION = "DISTRACTION_SAFETY_RESTRICTION"

    def visit(
        self,
        default_no_safety_restriction: typing.Callable[[], T_Result],
        distraction_safety_restriction: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiDeviceCapabilitiesSafetyRestrictions.DEFAULT_NO_SAFETY_RESTRICTION:
            return default_no_safety_restriction()
        if self is AssistantApiDeviceCapabilitiesSafetyRestrictions.DISTRACTION_SAFETY_RESTRICTION:
            return distraction_safety_restriction()
