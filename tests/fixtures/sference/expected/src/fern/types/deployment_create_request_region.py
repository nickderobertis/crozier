

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeploymentCreateRequestRegion(enum.StrEnum):
    EMEA = "emea"
    GLOBAL = "global"

    def visit(self, emea: typing.Callable[[], T_Result], global_: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeploymentCreateRequestRegion.EMEA:
            return emea()
        if self is DeploymentCreateRequestRegion.GLOBAL:
            return global_()
