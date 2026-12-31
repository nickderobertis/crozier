

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CommonManifestFieldsDeployedToItemDestinationOrganizationType(enum.StrEnum):
    SANDBOX = "sandbox"
    PRODUCTION = "production"

    def visit(self, sandbox: typing.Callable[[], T_Result], production: typing.Callable[[], T_Result]) -> T_Result:
        if self is CommonManifestFieldsDeployedToItemDestinationOrganizationType.SANDBOX:
            return sandbox()
        if self is CommonManifestFieldsDeployedToItemDestinationOrganizationType.PRODUCTION:
            return production()
