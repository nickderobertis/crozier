

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HealthReadyDataRedis(enum.StrEnum):
    CONNECTED = "connected"

    def visit(self, connected: typing.Callable[[], T_Result]) -> T_Result:
        if self is HealthReadyDataRedis.CONNECTED:
            return connected()
