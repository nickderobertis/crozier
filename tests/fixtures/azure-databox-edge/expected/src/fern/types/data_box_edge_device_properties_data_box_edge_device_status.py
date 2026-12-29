

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DataBoxEdgeDevicePropertiesDataBoxEdgeDeviceStatus(enum.StrEnum):
    """
    The status of the Data Box Edge/Gateway device.
    """

    READY_TO_SETUP = "ReadyToSetup"
    ONLINE = "Online"
    OFFLINE = "Offline"
    NEEDS_ATTENTION = "NeedsAttention"
    DISCONNECTED = "Disconnected"
    PARTIALLY_DISCONNECTED = "PartiallyDisconnected"

    def visit(
        self,
        ready_to_setup: typing.Callable[[], T_Result],
        online: typing.Callable[[], T_Result],
        offline: typing.Callable[[], T_Result],
        needs_attention: typing.Callable[[], T_Result],
        disconnected: typing.Callable[[], T_Result],
        partially_disconnected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DataBoxEdgeDevicePropertiesDataBoxEdgeDeviceStatus.READY_TO_SETUP:
            return ready_to_setup()
        if self is DataBoxEdgeDevicePropertiesDataBoxEdgeDeviceStatus.ONLINE:
            return online()
        if self is DataBoxEdgeDevicePropertiesDataBoxEdgeDeviceStatus.OFFLINE:
            return offline()
        if self is DataBoxEdgeDevicePropertiesDataBoxEdgeDeviceStatus.NEEDS_ATTENTION:
            return needs_attention()
        if self is DataBoxEdgeDevicePropertiesDataBoxEdgeDeviceStatus.DISCONNECTED:
            return disconnected()
        if self is DataBoxEdgeDevicePropertiesDataBoxEdgeDeviceStatus.PARTIALLY_DISCONNECTED:
            return partially_disconnected()
