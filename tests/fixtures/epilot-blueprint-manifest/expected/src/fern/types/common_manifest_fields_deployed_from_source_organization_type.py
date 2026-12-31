

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CommonManifestFieldsDeployedFromSourceOrganizationType(enum.StrEnum):
    SANDBOX = "sandbox"
    PRODUCTION = "production"

    def visit(self, sandbox: typing.Callable[[], T_Result], production: typing.Callable[[], T_Result]) -> T_Result:
        if self is CommonManifestFieldsDeployedFromSourceOrganizationType.SANDBOX:
            return sandbox()
        if self is CommonManifestFieldsDeployedFromSourceOrganizationType.PRODUCTION:
            return production()
