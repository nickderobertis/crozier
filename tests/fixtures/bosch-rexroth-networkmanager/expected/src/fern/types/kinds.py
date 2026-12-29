

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Kinds(enum.StrEnum):
    """
    Enum to differentiate between numerous network interfaces.
    """

    ETHERNET = "ethernet"
    WIFI = "wifi"
    BRIDGE = "bridge"
    VLAN = "vlan"

    def visit(
        self,
        ethernet: typing.Callable[[], T_Result],
        wifi: typing.Callable[[], T_Result],
        bridge: typing.Callable[[], T_Result],
        vlan: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Kinds.ETHERNET:
            return ethernet()
        if self is Kinds.WIFI:
            return wifi()
        if self is Kinds.BRIDGE:
            return bridge()
        if self is Kinds.VLAN:
            return vlan()
