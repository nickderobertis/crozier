

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorkspaceStatusPropertiesStatus(enum.StrEnum):
    CONNECTED = "connected"
    CONNECTING = "connecting"
    DISCONNECTED = "disconnected"
    ERROR = "error"

    def visit(
        self,
        connected: typing.Callable[[], T_Result],
        connecting: typing.Callable[[], T_Result],
        disconnected: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventWorkspaceStatusPropertiesStatus.CONNECTED:
            return connected()
        if self is EventWorkspaceStatusPropertiesStatus.CONNECTING:
            return connecting()
        if self is EventWorkspaceStatusPropertiesStatus.DISCONNECTED:
            return disconnected()
        if self is EventWorkspaceStatusPropertiesStatus.ERROR:
            return error()
