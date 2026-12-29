

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DhcpIdentifiers(enum.StrEnum):
    """
    Select dhcp identifier from rfc4361 or mac address. "mac" is required for windows dhcp servers with ipv4 address reservation
    """

    MAC = "mac"
    RFC4361 = "rfc4361"

    def visit(self, mac: typing.Callable[[], T_Result], rfc4361: typing.Callable[[], T_Result]) -> T_Result:
        if self is DhcpIdentifiers.MAC:
            return mac()
        if self is DhcpIdentifiers.RFC4361:
            return rfc4361()
