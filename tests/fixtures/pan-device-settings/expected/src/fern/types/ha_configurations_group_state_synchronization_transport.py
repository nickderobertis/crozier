

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HaConfigurationsGroupStateSynchronizationTransport(enum.StrEnum):
    """
    Session synchronization transport
    """

    ETHERNET = "ethernet"
    IP = "ip"
    UDP = "udp"

    def visit(
        self,
        ethernet: typing.Callable[[], T_Result],
        ip: typing.Callable[[], T_Result],
        udp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HaConfigurationsGroupStateSynchronizationTransport.ETHERNET:
            return ethernet()
        if self is HaConfigurationsGroupStateSynchronizationTransport.IP:
            return ip()
        if self is HaConfigurationsGroupStateSynchronizationTransport.UDP:
            return udp()
