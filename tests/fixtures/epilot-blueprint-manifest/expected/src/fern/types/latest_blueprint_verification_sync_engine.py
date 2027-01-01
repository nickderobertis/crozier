

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LatestBlueprintVerificationSyncEngine(enum.StrEnum):
    TERRAFORM = "terraform"
    V3 = "v3"

    def visit(self, terraform: typing.Callable[[], T_Result], v3: typing.Callable[[], T_Result]) -> T_Result:
        if self is LatestBlueprintVerificationSyncEngine.TERRAFORM:
            return terraform()
        if self is LatestBlueprintVerificationSyncEngine.V3:
            return v3()
