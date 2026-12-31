

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RelayTransportActivationResponseStatus(enum.StrEnum):
    UP = "up"

    def visit(self, up: typing.Callable[[], T_Result]) -> T_Result:
        if self is RelayTransportActivationResponseStatus.UP:
            return up()
