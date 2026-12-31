

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlertStatus(enum.StrEnum):
    ACTIVE = "active"
    RESOLVED = "resolved"

    def visit(self, active: typing.Callable[[], T_Result], resolved: typing.Callable[[], T_Result]) -> T_Result:
        if self is AlertStatus.ACTIVE:
            return active()
        if self is AlertStatus.RESOLVED:
            return resolved()
