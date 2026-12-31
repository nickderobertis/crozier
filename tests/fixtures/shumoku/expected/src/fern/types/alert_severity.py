

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlertSeverity(enum.StrEnum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"
    OK = "ok"

    def visit(
        self,
        critical: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        low: typing.Callable[[], T_Result],
        info: typing.Callable[[], T_Result],
        ok: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlertSeverity.CRITICAL:
            return critical()
        if self is AlertSeverity.HIGH:
            return high()
        if self is AlertSeverity.MEDIUM:
            return medium()
        if self is AlertSeverity.LOW:
            return low()
        if self is AlertSeverity.INFO:
            return info()
        if self is AlertSeverity.OK:
            return ok()
