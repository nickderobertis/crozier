

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CertificateOperationStatus(enum.StrEnum):
    IN_PROGRESS = "inProgress"
    COMPLETED = "completed"
    FAILED = "failed"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CertificateOperationStatus.IN_PROGRESS:
            return in_progress()
        if self is CertificateOperationStatus.COMPLETED:
            return completed()
        if self is CertificateOperationStatus.FAILED:
            return failed()
