

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReplacementViewAssemblyAvailability(enum.StrEnum):
    NONE = "none"
    PENDING = "pending"
    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        available: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReplacementViewAssemblyAvailability.NONE:
            return none()
        if self is ReplacementViewAssemblyAvailability.PENDING:
            return pending()
        if self is ReplacementViewAssemblyAvailability.AVAILABLE:
            return available()
        if self is ReplacementViewAssemblyAvailability.UNAVAILABLE:
            return unavailable()
