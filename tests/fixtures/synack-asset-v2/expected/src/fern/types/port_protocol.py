

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PortProtocol(enum.StrEnum):
    TCP = "tcp"
    UDP = "udp"

    def visit(self, tcp: typing.Callable[[], T_Result], udp: typing.Callable[[], T_Result]) -> T_Result:
        if self is PortProtocol.TCP:
            return tcp()
        if self is PortProtocol.UDP:
            return udp()
