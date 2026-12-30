

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSupportedFeaturesCrossDeviceBroadcastVersion(enum.StrEnum):
    """
    The version of cross device broadcast (ie; broadcast on torus) which the client supports.
    """

    CROSS_DEVICE_BROADCAST_NOT_SUPPORTED = "CROSS_DEVICE_BROADCAST_NOT_SUPPORTED"
    CROSS_DEVICE_BROADCAST_V1 = "CROSS_DEVICE_BROADCAST_V1"

    def visit(
        self,
        cross_device_broadcast_not_supported: typing.Callable[[], T_Result],
        cross_device_broadcast_v1: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSupportedFeaturesCrossDeviceBroadcastVersion.CROSS_DEVICE_BROADCAST_NOT_SUPPORTED:
            return cross_device_broadcast_not_supported()
        if self is AssistantApiSupportedFeaturesCrossDeviceBroadcastVersion.CROSS_DEVICE_BROADCAST_V1:
            return cross_device_broadcast_v1()
