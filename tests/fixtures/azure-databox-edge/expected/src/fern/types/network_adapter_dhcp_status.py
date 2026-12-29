

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NetworkAdapterDhcpStatus(enum.StrEnum):
    """
    Value indicating whether this adapter has DHCP enabled.
    """

    DISABLED = "Disabled"
    ENABLED = "Enabled"

    def visit(self, disabled: typing.Callable[[], T_Result], enabled: typing.Callable[[], T_Result]) -> T_Result:
        if self is NetworkAdapterDhcpStatus.DISABLED:
            return disabled()
        if self is NetworkAdapterDhcpStatus.ENABLED:
            return enabled()
