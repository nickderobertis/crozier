

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InfrastructureComponentCapacity(enum.StrEnum):
    AVAILABLE = "AVAILABLE"
    BUSY = "BUSY"
    UNKNOWN = "UNKNOWN"

    def visit(
        self,
        available: typing.Callable[[], T_Result],
        busy: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InfrastructureComponentCapacity.AVAILABLE:
            return available()
        if self is InfrastructureComponentCapacity.BUSY:
            return busy()
        if self is InfrastructureComponentCapacity.UNKNOWN:
            return unknown()
