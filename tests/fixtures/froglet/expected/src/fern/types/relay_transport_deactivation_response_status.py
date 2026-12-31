

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RelayTransportDeactivationResponseStatus(enum.StrEnum):
    RESERVED = "reserved"
    UP = "up"

    def visit(self, reserved: typing.Callable[[], T_Result], up: typing.Callable[[], T_Result]) -> T_Result:
        if self is RelayTransportDeactivationResponseStatus.RESERVED:
            return reserved()
        if self is RelayTransportDeactivationResponseStatus.UP:
            return up()
