

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ArpProtocolHardwareId(enum.StrEnum):
    """
    Arp protocol hardware identifier of interface. Only ethernet devices are editable
    """

    ETHERNET = "ethernet"
    NONE = "none"

    def visit(self, ethernet: typing.Callable[[], T_Result], none: typing.Callable[[], T_Result]) -> T_Result:
        if self is ArpProtocolHardwareId.ETHERNET:
            return ethernet()
        if self is ArpProtocolHardwareId.NONE:
            return none()
