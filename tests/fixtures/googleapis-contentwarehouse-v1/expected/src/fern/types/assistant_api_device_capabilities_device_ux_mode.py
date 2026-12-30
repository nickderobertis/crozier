

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiDeviceCapabilitiesDeviceUxMode(enum.StrEnum):
    """
    Capabilities related to Android tablet UX experience.
    """

    DEVICE_UX_MODE_DEFAULT = "DEVICE_UX_MODE_DEFAULT"
    DEVICE_UX_MODE_SUPPORT_LIMITED_SHARED_LOCKSCREEN = "DEVICE_UX_MODE_SUPPORT_LIMITED_SHARED_LOCKSCREEN"

    def visit(
        self,
        device_ux_mode_default: typing.Callable[[], T_Result],
        device_ux_mode_support_limited_shared_lockscreen: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiDeviceCapabilitiesDeviceUxMode.DEVICE_UX_MODE_DEFAULT:
            return device_ux_mode_default()
        if self is AssistantApiDeviceCapabilitiesDeviceUxMode.DEVICE_UX_MODE_SUPPORT_LIMITED_SHARED_LOCKSCREEN:
            return device_ux_mode_support_limited_shared_lockscreen()
