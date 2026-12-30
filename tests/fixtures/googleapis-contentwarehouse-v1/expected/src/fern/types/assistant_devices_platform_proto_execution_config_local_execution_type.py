

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantDevicesPlatformProtoExecutionConfigLocalExecutionType(enum.StrEnum):
    """
    Specifies how to execute this Action when it is invoked locally (from the same device.)
    """

    DEFAULT = "DEFAULT"
    CLOUD = "CLOUD"

    def visit(self, default: typing.Callable[[], T_Result], cloud: typing.Callable[[], T_Result]) -> T_Result:
        if self is AssistantDevicesPlatformProtoExecutionConfigLocalExecutionType.DEFAULT:
            return default()
        if self is AssistantDevicesPlatformProtoExecutionConfigLocalExecutionType.CLOUD:
            return cloud()
