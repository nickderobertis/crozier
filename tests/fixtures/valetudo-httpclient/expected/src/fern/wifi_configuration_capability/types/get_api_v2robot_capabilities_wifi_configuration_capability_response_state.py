

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseState(enum.StrEnum):
    CONNECTED = "connected"
    NOT_CONNECTED = "not_connected"
    UNKNOWN = "unknown"

    def visit(
        self,
        connected: typing.Callable[[], T_Result],
        not_connected: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseState.CONNECTED:
            return connected()
        if self is GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseState.NOT_CONNECTED:
            return not_connected()
        if self is GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseState.UNKNOWN:
            return unknown()
