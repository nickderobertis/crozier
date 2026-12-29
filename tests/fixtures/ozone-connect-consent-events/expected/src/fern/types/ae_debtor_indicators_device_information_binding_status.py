

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeDebtorIndicatorsDeviceInformationBindingStatus(enum.StrEnum):
    """
    Current status of the device binding
    """

    ACTIVE = "Active"
    EXPIRED = "Expired"
    REVOKED = "Revoked"
    SUSPENDED = "Suspended"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        revoked: typing.Callable[[], T_Result],
        suspended: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeDebtorIndicatorsDeviceInformationBindingStatus.ACTIVE:
            return active()
        if self is AeDebtorIndicatorsDeviceInformationBindingStatus.EXPIRED:
            return expired()
        if self is AeDebtorIndicatorsDeviceInformationBindingStatus.REVOKED:
            return revoked()
        if self is AeDebtorIndicatorsDeviceInformationBindingStatus.SUSPENDED:
            return suspended()
