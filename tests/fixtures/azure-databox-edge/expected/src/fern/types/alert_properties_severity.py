

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlertPropertiesSeverity(enum.StrEnum):
    """
    Severity of the alert.
    """

    INFORMATIONAL = "Informational"
    WARNING = "Warning"
    CRITICAL = "Critical"

    def visit(
        self,
        informational: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
        critical: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlertPropertiesSeverity.INFORMATIONAL:
            return informational()
        if self is AlertPropertiesSeverity.WARNING:
            return warning()
        if self is AlertPropertiesSeverity.CRITICAL:
            return critical()
