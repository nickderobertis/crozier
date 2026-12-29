

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetServiceRequestServiceName(enum.StrEnum):
    GRATUITOUS_ARP = "gratuitous-arp"
    MDNS = "mdns"
    LLMNR = "llmnr"
    UPNP = "upnp"
    MDNS_RESOVLER = "mdns-resovler"

    def visit(
        self,
        gratuitous_arp: typing.Callable[[], T_Result],
        mdns: typing.Callable[[], T_Result],
        llmnr: typing.Callable[[], T_Result],
        upnp: typing.Callable[[], T_Result],
        mdns_resovler: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetServiceRequestServiceName.GRATUITOUS_ARP:
            return gratuitous_arp()
        if self is GetServiceRequestServiceName.MDNS:
            return mdns()
        if self is GetServiceRequestServiceName.LLMNR:
            return llmnr()
        if self is GetServiceRequestServiceName.UPNP:
            return upnp()
        if self is GetServiceRequestServiceName.MDNS_RESOVLER:
            return mdns_resovler()
