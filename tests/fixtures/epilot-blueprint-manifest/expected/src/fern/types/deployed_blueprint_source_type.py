

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeployedBlueprintSourceType(enum.StrEnum):
    DEPLOY = "deploy"

    def visit(self, deploy: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeployedBlueprintSourceType.DEPLOY:
            return deploy()
