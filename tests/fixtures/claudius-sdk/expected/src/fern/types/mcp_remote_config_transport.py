

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class McpRemoteConfigTransport(enum.StrEnum):
    """
    Transport type for the remote server. Defaults to 'sse' if not specified.
    """

    HTTP = "http"
    SSE = "sse"

    def visit(self, http: typing.Callable[[], T_Result], sse: typing.Callable[[], T_Result]) -> T_Result:
        if self is McpRemoteConfigTransport.HTTP:
            return http()
        if self is McpRemoteConfigTransport.SSE:
            return sse()
