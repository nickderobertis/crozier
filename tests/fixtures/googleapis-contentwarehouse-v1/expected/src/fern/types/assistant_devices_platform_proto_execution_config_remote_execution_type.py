

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantDevicesPlatformProtoExecutionConfigRemoteExecutionType(enum.StrEnum):
    """
    Specifies how to execute this Action when it is invoked remotely (from a different device.)
    """

    DEFAULT = "DEFAULT"
    CLOUD = "CLOUD"

    def visit(self, default: typing.Callable[[], T_Result], cloud: typing.Callable[[], T_Result]) -> T_Result:
        if self is AssistantDevicesPlatformProtoExecutionConfigRemoteExecutionType.DEFAULT:
            return default()
        if self is AssistantDevicesPlatformProtoExecutionConfigRemoteExecutionType.CLOUD:
            return cloud()
