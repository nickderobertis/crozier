

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintVerificationJobSyncEngine(enum.StrEnum):
    """
    Install engine used by the linked installation job, when known.
    """

    TERRAFORM = "terraform"
    V3 = "v3"

    def visit(self, terraform: typing.Callable[[], T_Result], v3: typing.Callable[[], T_Result]) -> T_Result:
        if self is BlueprintVerificationJobSyncEngine.TERRAFORM:
            return terraform()
        if self is BlueprintVerificationJobSyncEngine.V3:
            return v3()
