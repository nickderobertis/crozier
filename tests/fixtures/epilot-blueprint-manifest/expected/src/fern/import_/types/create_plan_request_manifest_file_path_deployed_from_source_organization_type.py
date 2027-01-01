

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreatePlanRequestManifestFilePathDeployedFromSourceOrganizationType(enum.StrEnum):
    SANDBOX = "sandbox"
    PRODUCTION = "production"

    def visit(self, sandbox: typing.Callable[[], T_Result], production: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreatePlanRequestManifestFilePathDeployedFromSourceOrganizationType.SANDBOX:
            return sandbox()
        if self is CreatePlanRequestManifestFilePathDeployedFromSourceOrganizationType.PRODUCTION:
            return production()
