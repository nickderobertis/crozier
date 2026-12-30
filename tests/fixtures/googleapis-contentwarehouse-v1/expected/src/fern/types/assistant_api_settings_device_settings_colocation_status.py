

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsDeviceSettingsColocationStatus(enum.StrEnum):
    """
    Status of colocation. go/co-location-work-v2 Note: this is a cache at the Assistant level. The source of truth is inside CastAuthenticationServer, which is only used for Home devices.
    """

    COLOCATION_UNKNOWN = "COLOCATION_UNKNOWN"
    COLOCATION_ESTABLISHED = "COLOCATION_ESTABLISHED"
    COLOCATION_NOT_ESTABLISHED = "COLOCATION_NOT_ESTABLISHED"
    COLOCATION_NOT_SUPPORTED = "COLOCATION_NOT_SUPPORTED"

    def visit(
        self,
        colocation_unknown: typing.Callable[[], T_Result],
        colocation_established: typing.Callable[[], T_Result],
        colocation_not_established: typing.Callable[[], T_Result],
        colocation_not_supported: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsDeviceSettingsColocationStatus.COLOCATION_UNKNOWN:
            return colocation_unknown()
        if self is AssistantApiSettingsDeviceSettingsColocationStatus.COLOCATION_ESTABLISHED:
            return colocation_established()
        if self is AssistantApiSettingsDeviceSettingsColocationStatus.COLOCATION_NOT_ESTABLISHED:
            return colocation_not_established()
        if self is AssistantApiSettingsDeviceSettingsColocationStatus.COLOCATION_NOT_SUPPORTED:
            return colocation_not_supported()
