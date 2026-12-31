

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HealthReadyDataDatabase(enum.StrEnum):
    CONNECTED = "connected"

    def visit(self, connected: typing.Callable[[], T_Result]) -> T_Result:
        if self is HealthReadyDataDatabase.CONNECTED:
            return connected()
