

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintInstallationJobSyncEngine(enum.StrEnum):
    """
    Engine used for this install job
    """

    TERRAFORM = "terraform"
    V3 = "v3"

    def visit(self, terraform: typing.Callable[[], T_Result], v3: typing.Callable[[], T_Result]) -> T_Result:
        if self is BlueprintInstallationJobSyncEngine.TERRAFORM:
            return terraform()
        if self is BlueprintInstallationJobSyncEngine.V3:
            return v3()
