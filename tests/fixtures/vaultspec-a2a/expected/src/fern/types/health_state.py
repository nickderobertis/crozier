

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HealthState(enum.StrEnum):
    """
    A factual binary health axis whose evidence may still be unknown.
    """

    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"
    UNKNOWN = "unknown"

    def visit(
        self,
        available: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HealthState.AVAILABLE:
            return available()
        if self is HealthState.UNAVAILABLE:
            return unavailable()
        if self is HealthState.UNKNOWN:
            return unknown()
