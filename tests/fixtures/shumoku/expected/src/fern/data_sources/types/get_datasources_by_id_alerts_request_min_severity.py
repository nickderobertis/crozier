

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetDatasourcesByIdAlertsRequestMinSeverity(enum.StrEnum):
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
        if self is GetDatasourcesByIdAlertsRequestMinSeverity.CRITICAL:
            return critical()
        if self is GetDatasourcesByIdAlertsRequestMinSeverity.HIGH:
            return high()
        if self is GetDatasourcesByIdAlertsRequestMinSeverity.MEDIUM:
            return medium()
        if self is GetDatasourcesByIdAlertsRequestMinSeverity.LOW:
            return low()
        if self is GetDatasourcesByIdAlertsRequestMinSeverity.INFO:
            return info()
        if self is GetDatasourcesByIdAlertsRequestMinSeverity.OK:
            return ok()
