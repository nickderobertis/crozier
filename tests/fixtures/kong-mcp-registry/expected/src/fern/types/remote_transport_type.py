

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RemoteTransportType(enum.StrEnum):
    """
    Transport type
    """

    STREAMABLE_HTTP = "streamable-http"

    def visit(self, streamable_http: typing.Callable[[], T_Result]) -> T_Result:
        if self is RemoteTransportType.STREAMABLE_HTTP:
            return streamable_http()
