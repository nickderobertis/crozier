

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IoTRolePropertiesHostPlatform(enum.StrEnum):
    """
    Host OS supported by the IoT role.
    """

    WINDOWS = "Windows"
    LINUX = "Linux"

    def visit(self, windows: typing.Callable[[], T_Result], linux: typing.Callable[[], T_Result]) -> T_Result:
        if self is IoTRolePropertiesHostPlatform.WINDOWS:
            return windows()
        if self is IoTRolePropertiesHostPlatform.LINUX:
            return linux()
