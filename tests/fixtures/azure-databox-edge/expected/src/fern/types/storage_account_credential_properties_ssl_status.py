

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StorageAccountCredentialPropertiesSslStatus(enum.StrEnum):
    """
    Signifies whether SSL needs to be enabled or not.
    """

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    def visit(self, enabled: typing.Callable[[], T_Result], disabled: typing.Callable[[], T_Result]) -> T_Result:
        if self is StorageAccountCredentialPropertiesSslStatus.ENABLED:
            return enabled()
        if self is StorageAccountCredentialPropertiesSslStatus.DISABLED:
            return disabled()
