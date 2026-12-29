

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RawCertificateDataAuthenticationType(enum.StrEnum):
    """
    The authentication type.
    """

    INVALID = "Invalid"
    AZURE_ACTIVE_DIRECTORY = "AzureActiveDirectory"

    def visit(
        self, invalid: typing.Callable[[], T_Result], azure_active_directory: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is RawCertificateDataAuthenticationType.INVALID:
            return invalid()
        if self is RawCertificateDataAuthenticationType.AZURE_ACTIVE_DIRECTORY:
            return azure_active_directory()
