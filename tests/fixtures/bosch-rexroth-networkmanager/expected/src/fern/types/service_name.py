

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ServiceName(enum.StrEnum):
    """
    The name of the service
    """

    GRATUITOUS_ARP = "gratuitous-arp"
    MDNS = "mdns"
    LLMNR = "llmnr"
    UPNP = "upnp"
    MDNS_RESOLVER = "mdns-resolver"

    def visit(
        self,
        gratuitous_arp: typing.Callable[[], T_Result],
        mdns: typing.Callable[[], T_Result],
        llmnr: typing.Callable[[], T_Result],
        upnp: typing.Callable[[], T_Result],
        mdns_resolver: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ServiceName.GRATUITOUS_ARP:
            return gratuitous_arp()
        if self is ServiceName.MDNS:
            return mdns()
        if self is ServiceName.LLMNR:
            return llmnr()
        if self is ServiceName.UPNP:
            return upnp()
        if self is ServiceName.MDNS_RESOLVER:
            return mdns_resolver()
