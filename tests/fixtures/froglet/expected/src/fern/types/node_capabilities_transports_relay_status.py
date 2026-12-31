

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NodeCapabilitiesTransportsRelayStatus(enum.StrEnum):
    DISABLED = "disabled"
    RESERVED = "reserved"
    STARTING = "starting"
    UP = "up"
    DOWN = "down"

    def visit(
        self,
        disabled: typing.Callable[[], T_Result],
        reserved: typing.Callable[[], T_Result],
        starting: typing.Callable[[], T_Result],
        up: typing.Callable[[], T_Result],
        down: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NodeCapabilitiesTransportsRelayStatus.DISABLED:
            return disabled()
        if self is NodeCapabilitiesTransportsRelayStatus.RESERVED:
            return reserved()
        if self is NodeCapabilitiesTransportsRelayStatus.STARTING:
            return starting()
        if self is NodeCapabilitiesTransportsRelayStatus.UP:
            return up()
        if self is NodeCapabilitiesTransportsRelayStatus.DOWN:
            return down()
