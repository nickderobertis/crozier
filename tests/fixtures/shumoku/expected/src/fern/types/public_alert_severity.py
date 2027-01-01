

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicAlertSeverity(enum.StrEnum):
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
        if self is PublicAlertSeverity.CRITICAL:
            return critical()
        if self is PublicAlertSeverity.HIGH:
            return high()
        if self is PublicAlertSeverity.MEDIUM:
            return medium()
        if self is PublicAlertSeverity.LOW:
            return low()
        if self is PublicAlertSeverity.INFO:
            return info()
        if self is PublicAlertSeverity.OK:
            return ok()
