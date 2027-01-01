

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HostStatus(enum.StrEnum):
    UP = "up"
    DOWN = "down"
    UNKNOWN = "unknown"

    def visit(
        self,
        up: typing.Callable[[], T_Result],
        down: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HostStatus.UP:
            return up()
        if self is HostStatus.DOWN:
            return down()
        if self is HostStatus.UNKNOWN:
            return unknown()
