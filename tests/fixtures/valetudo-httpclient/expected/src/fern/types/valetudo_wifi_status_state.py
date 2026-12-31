

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValetudoWifiStatusState(enum.StrEnum):
    CONNECTED = "connected"
    NOT_CONNECTED = "not_connected"
    UNKNOWN = "unknown"

    def visit(
        self,
        connected: typing.Callable[[], T_Result],
        not_connected: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ValetudoWifiStatusState.CONNECTED:
            return connected()
        if self is ValetudoWifiStatusState.NOT_CONNECTED:
            return not_connected()
        if self is ValetudoWifiStatusState.UNKNOWN:
            return unknown()
