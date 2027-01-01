

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class VerifyBlueprintRequestSyncEngine(enum.StrEnum):
    """
    Optional install engine hint. Usually inferred from installation_job_id.
    """

    TERRAFORM = "terraform"
    V3 = "v3"

    def visit(self, terraform: typing.Callable[[], T_Result], v3: typing.Callable[[], T_Result]) -> T_Result:
        if self is VerifyBlueprintRequestSyncEngine.TERRAFORM:
            return terraform()
        if self is VerifyBlueprintRequestSyncEngine.V3:
            return v3()
