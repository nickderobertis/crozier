

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RelayWithdrawalResultStatus(enum.StrEnum):
    """
    `reserved` means no exact relay grant remains. `shared_active` means this publication was removed from the relay allowlist while another exact publication keeps the node tunnel connected.
    """

    RESERVED = "reserved"
    SHARED_ACTIVE = "shared_active"

    def visit(self, reserved: typing.Callable[[], T_Result], shared_active: typing.Callable[[], T_Result]) -> T_Result:
        if self is RelayWithdrawalResultStatus.RESERVED:
            return reserved()
        if self is RelayWithdrawalResultStatus.SHARED_ACTIVE:
            return shared_active()
