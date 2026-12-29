

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DevEnvironmentConfigurationRequestIdeThree(enum.StrEnum):
    ZED = "zed"

    def visit(self, zed: typing.Callable[[], T_Result]) -> T_Result:
        if self is DevEnvironmentConfigurationRequestIdeThree.ZED:
            return zed()
