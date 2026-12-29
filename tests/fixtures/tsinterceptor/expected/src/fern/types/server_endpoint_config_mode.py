

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ServerEndpointConfigMode(enum.StrEnum):
    SSE = "sse"
    STREAMABLE = "streamable"

    def visit(self, sse: typing.Callable[[], T_Result], streamable: typing.Callable[[], T_Result]) -> T_Result:
        if self is ServerEndpointConfigMode.SSE:
            return sse()
        if self is ServerEndpointConfigMode.STREAMABLE:
            return streamable()
