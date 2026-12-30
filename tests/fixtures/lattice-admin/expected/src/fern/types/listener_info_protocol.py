

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ListenerInfoProtocol(enum.StrEnum):
    """
    Protocol
    """

    HTTP11 = "HTTP/1.1"
    HTTP2 = "HTTP/2"
    G_RPC = "gRPC"
    TCP = "TCP"

    def visit(
        self,
        http11: typing.Callable[[], T_Result],
        http2: typing.Callable[[], T_Result],
        g_rpc: typing.Callable[[], T_Result],
        tcp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ListenerInfoProtocol.HTTP11:
            return http11()
        if self is ListenerInfoProtocol.HTTP2:
            return http2()
        if self is ListenerInfoProtocol.G_RPC:
            return g_rpc()
        if self is ListenerInfoProtocol.TCP:
            return tcp()
