

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiDeviceCapabilitiesAssistantCapability(enum.StrEnum):
    """
    Capabilities if surface supports Google Assistant.
    """

    UNKNOWN = "UNKNOWN"
    SUPPORTED = "SUPPORTED"
    UNSUPPORTED = "UNSUPPORTED"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        supported: typing.Callable[[], T_Result],
        unsupported: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiDeviceCapabilitiesAssistantCapability.UNKNOWN:
            return unknown()
        if self is AssistantApiDeviceCapabilitiesAssistantCapability.SUPPORTED:
            return supported()
        if self is AssistantApiDeviceCapabilitiesAssistantCapability.UNSUPPORTED:
            return unsupported()
