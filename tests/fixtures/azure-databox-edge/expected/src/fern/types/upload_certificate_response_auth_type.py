

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UploadCertificateResponseAuthType(enum.StrEnum):
    """
    Specifies authentication type.
    """

    INVALID = "Invalid"
    AZURE_ACTIVE_DIRECTORY = "AzureActiveDirectory"

    def visit(
        self, invalid: typing.Callable[[], T_Result], azure_active_directory: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is UploadCertificateResponseAuthType.INVALID:
            return invalid()
        if self is UploadCertificateResponseAuthType.AZURE_ACTIVE_DIRECTORY:
            return azure_active_directory()
