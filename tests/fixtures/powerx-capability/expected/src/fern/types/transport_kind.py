

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransportKind(enum.StrEnum):
    HTTP = "http"
    GRPC = "grpc"
    MCP = "mcp"
    AGENT = "agent"

    def visit(
        self,
        http: typing.Callable[[], T_Result],
        grpc: typing.Callable[[], T_Result],
        mcp: typing.Callable[[], T_Result],
        agent: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TransportKind.HTTP:
            return http()
        if self is TransportKind.GRPC:
            return grpc()
        if self is TransportKind.MCP:
            return mcp()
        if self is TransportKind.AGENT:
            return agent()
