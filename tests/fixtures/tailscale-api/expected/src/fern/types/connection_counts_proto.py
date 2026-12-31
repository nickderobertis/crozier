

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConnectionCountsProto(enum.StrEnum):
    """
    IP protocol name (or number if no name used).
    """

    AH = "ah"
    DCCP = "dccp"
    EGP = "egp"
    ESP = "esp"
    GRE = "gre"
    ICMP = "icmp"
    IGMP = "igmp"
    IGP = "igp"
    IPV4 = "ipv4"
    IPV6ICMP = "ipv6-icmp"
    SCTP = "sctp"
    TCP = "tcp"
    UDP = "udp"

    def visit(
        self,
        ah: typing.Callable[[], T_Result],
        dccp: typing.Callable[[], T_Result],
        egp: typing.Callable[[], T_Result],
        esp: typing.Callable[[], T_Result],
        gre: typing.Callable[[], T_Result],
        icmp: typing.Callable[[], T_Result],
        igmp: typing.Callable[[], T_Result],
        igp: typing.Callable[[], T_Result],
        ipv4: typing.Callable[[], T_Result],
        ipv6icmp: typing.Callable[[], T_Result],
        sctp: typing.Callable[[], T_Result],
        tcp: typing.Callable[[], T_Result],
        udp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConnectionCountsProto.AH:
            return ah()
        if self is ConnectionCountsProto.DCCP:
            return dccp()
        if self is ConnectionCountsProto.EGP:
            return egp()
        if self is ConnectionCountsProto.ESP:
            return esp()
        if self is ConnectionCountsProto.GRE:
            return gre()
        if self is ConnectionCountsProto.ICMP:
            return icmp()
        if self is ConnectionCountsProto.IGMP:
            return igmp()
        if self is ConnectionCountsProto.IGP:
            return igp()
        if self is ConnectionCountsProto.IPV4:
            return ipv4()
        if self is ConnectionCountsProto.IPV6ICMP:
            return ipv6icmp()
        if self is ConnectionCountsProto.SCTP:
            return sctp()
        if self is ConnectionCountsProto.TCP:
            return tcp()
        if self is ConnectionCountsProto.UDP:
            return udp()
