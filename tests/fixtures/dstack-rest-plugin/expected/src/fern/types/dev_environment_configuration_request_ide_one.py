

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DevEnvironmentConfigurationRequestIdeOne(enum.StrEnum):
    CURSOR = "cursor"

    def visit(self, cursor: typing.Callable[[], T_Result]) -> T_Result:
        if self is DevEnvironmentConfigurationRequestIdeOne.CURSOR:
            return cursor()
