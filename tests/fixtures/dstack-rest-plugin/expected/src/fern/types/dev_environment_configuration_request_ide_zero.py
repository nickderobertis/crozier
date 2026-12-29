

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DevEnvironmentConfigurationRequestIdeZero(enum.StrEnum):
    VSCODE = "vscode"

    def visit(self, vscode: typing.Callable[[], T_Result]) -> T_Result:
        if self is DevEnvironmentConfigurationRequestIdeZero.VSCODE:
            return vscode()
