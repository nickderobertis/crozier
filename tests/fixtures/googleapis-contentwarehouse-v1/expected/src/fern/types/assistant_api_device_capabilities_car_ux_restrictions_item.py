

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiDeviceCapabilitiesCarUxRestrictionsItem(enum.StrEnum):
    UX_RESTRICTIONS_UNSPECIFIED = "UX_RESTRICTIONS_UNSPECIFIED"
    UX_RESTRICTIONS_BASELINE = "UX_RESTRICTIONS_BASELINE"
    UX_RESTRICTIONS_FULLY_RESTRICTED = "UX_RESTRICTIONS_FULLY_RESTRICTED"
    UX_RESTRICTIONS_NO_KEYBOARD = "UX_RESTRICTIONS_NO_KEYBOARD"
    UX_RESTRICTIONS_NO_VIDEO = "UX_RESTRICTIONS_NO_VIDEO"

    def visit(
        self,
        ux_restrictions_unspecified: typing.Callable[[], T_Result],
        ux_restrictions_baseline: typing.Callable[[], T_Result],
        ux_restrictions_fully_restricted: typing.Callable[[], T_Result],
        ux_restrictions_no_keyboard: typing.Callable[[], T_Result],
        ux_restrictions_no_video: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiDeviceCapabilitiesCarUxRestrictionsItem.UX_RESTRICTIONS_UNSPECIFIED:
            return ux_restrictions_unspecified()
        if self is AssistantApiDeviceCapabilitiesCarUxRestrictionsItem.UX_RESTRICTIONS_BASELINE:
            return ux_restrictions_baseline()
        if self is AssistantApiDeviceCapabilitiesCarUxRestrictionsItem.UX_RESTRICTIONS_FULLY_RESTRICTED:
            return ux_restrictions_fully_restricted()
        if self is AssistantApiDeviceCapabilitiesCarUxRestrictionsItem.UX_RESTRICTIONS_NO_KEYBOARD:
            return ux_restrictions_no_keyboard()
        if self is AssistantApiDeviceCapabilitiesCarUxRestrictionsItem.UX_RESTRICTIONS_NO_VIDEO:
            return ux_restrictions_no_video()
