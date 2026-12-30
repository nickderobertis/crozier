

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScanJobStatus(enum.StrEnum):
    PENDING = "pending"
    DISCOVERING = "discovering"
    SCANNING = "scanning"
    COMPLETE = "complete"
    ERROR = "error"
    CANCELED = "canceled"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        discovering: typing.Callable[[], T_Result],
        scanning: typing.Callable[[], T_Result],
        complete: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ScanJobStatus.PENDING:
            return pending()
        if self is ScanJobStatus.DISCOVERING:
            return discovering()
        if self is ScanJobStatus.SCANNING:
            return scanning()
        if self is ScanJobStatus.COMPLETE:
            return complete()
        if self is ScanJobStatus.ERROR:
            return error()
        if self is ScanJobStatus.CANCELED:
            return canceled()
