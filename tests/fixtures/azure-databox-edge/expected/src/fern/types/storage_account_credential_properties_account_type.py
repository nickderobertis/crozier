

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StorageAccountCredentialPropertiesAccountType(enum.StrEnum):
    """
    Type of storage accessed on the storage account.
    """

    GENERAL_PURPOSE_STORAGE = "GeneralPurposeStorage"
    BLOB_STORAGE = "BlobStorage"

    def visit(
        self, general_purpose_storage: typing.Callable[[], T_Result], blob_storage: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is StorageAccountCredentialPropertiesAccountType.GENERAL_PURPOSE_STORAGE:
            return general_purpose_storage()
        if self is StorageAccountCredentialPropertiesAccountType.BLOB_STORAGE:
            return blob_storage()
