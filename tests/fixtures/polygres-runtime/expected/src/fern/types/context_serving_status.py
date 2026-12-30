

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextServingStatus(enum.StrEnum):
    AVAILABLE = "available"
    BLOCKED = "blocked"

    def visit(self, available: typing.Callable[[], T_Result], blocked: typing.Callable[[], T_Result]) -> T_Result:
        if self is ContextServingStatus.AVAILABLE:
            return available()
        if self is ContextServingStatus.BLOCKED:
            return blocked()
