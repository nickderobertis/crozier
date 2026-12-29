

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeploymentResponseModelSource(enum.StrEnum):
    PLATFORM = "platform"
    CUSTOM = "custom"

    def visit(self, platform: typing.Callable[[], T_Result], custom: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeploymentResponseModelSource.PLATFORM:
            return platform()
        if self is DeploymentResponseModelSource.CUSTOM:
            return custom()
