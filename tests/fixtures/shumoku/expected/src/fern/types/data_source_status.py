

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DataSourceStatus(enum.StrEnum):
    CONNECTED = "connected"
    DISCONNECTED = "disconnected"
    UNKNOWN = "unknown"

    def visit(
        self,
        connected: typing.Callable[[], T_Result],
        disconnected: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DataSourceStatus.CONNECTED:
            return connected()
        if self is DataSourceStatus.DISCONNECTED:
            return disconnected()
        if self is DataSourceStatus.UNKNOWN:
            return unknown()
