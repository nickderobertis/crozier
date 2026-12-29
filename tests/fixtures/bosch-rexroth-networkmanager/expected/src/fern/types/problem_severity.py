

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProblemSeverity(enum.StrEnum):
    """
    Severity of a problem as defined RFC5424 of the Syslog standard, see https://tools.ietf.org/html/rfc5424
    """

    EMERGENCY = "Emergency"
    ALERT = "Alert"
    CRITICAL = "Critical"
    ERROR = "Error"
    WARNING = "Warning"
    NOTICE = "Notice"
    INFORMATIONAL = "Informational"
    DEBUG = "Debug"

    def visit(
        self,
        emergency: typing.Callable[[], T_Result],
        alert: typing.Callable[[], T_Result],
        critical: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
        notice: typing.Callable[[], T_Result],
        informational: typing.Callable[[], T_Result],
        debug: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProblemSeverity.EMERGENCY:
            return emergency()
        if self is ProblemSeverity.ALERT:
            return alert()
        if self is ProblemSeverity.CRITICAL:
            return critical()
        if self is ProblemSeverity.ERROR:
            return error()
        if self is ProblemSeverity.WARNING:
            return warning()
        if self is ProblemSeverity.NOTICE:
            return notice()
        if self is ProblemSeverity.INFORMATIONAL:
            return informational()
        if self is ProblemSeverity.DEBUG:
            return debug()
