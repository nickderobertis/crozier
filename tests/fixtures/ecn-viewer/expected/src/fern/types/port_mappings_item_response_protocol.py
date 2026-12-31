

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PortMappingsItemResponseProtocol(enum.StrEnum):
    TCP = "tcp"
    UDP = "udp"

    def visit(self, tcp: typing.Callable[[], T_Result], udp: typing.Callable[[], T_Result]) -> T_Result:
        if self is PortMappingsItemResponseProtocol.TCP:
            return tcp()
        if self is PortMappingsItemResponseProtocol.UDP:
            return udp()
