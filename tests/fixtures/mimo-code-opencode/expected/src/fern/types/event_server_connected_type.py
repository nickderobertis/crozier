

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventServerConnectedType(enum.StrEnum):
    SERVER_CONNECTED = "server.connected"

    def visit(self, server_connected: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventServerConnectedType.SERVER_CONNECTED:
            return server_connected()
