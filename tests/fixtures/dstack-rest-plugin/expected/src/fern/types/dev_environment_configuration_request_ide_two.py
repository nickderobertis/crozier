

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DevEnvironmentConfigurationRequestIdeTwo(enum.StrEnum):
    WINDSURF = "windsurf"

    def visit(self, windsurf: typing.Callable[[], T_Result]) -> T_Result:
        if self is DevEnvironmentConfigurationRequestIdeTwo.WINDSURF:
            return windsurf()
