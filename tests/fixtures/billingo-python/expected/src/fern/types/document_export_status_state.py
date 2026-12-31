

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentExportStatusState(enum.StrEnum):
    FAIL = "fail"
    PENDING = "pending"
    PROCESSING = "processing"
    SUCCESS = "success"
    WARNING = "warning"

    def visit(
        self,
        fail: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentExportStatusState.FAIL:
            return fail()
        if self is DocumentExportStatusState.PENDING:
            return pending()
        if self is DocumentExportStatusState.PROCESSING:
            return processing()
        if self is DocumentExportStatusState.SUCCESS:
            return success()
        if self is DocumentExportStatusState.WARNING:
            return warning()
