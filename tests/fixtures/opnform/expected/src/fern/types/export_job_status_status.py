

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExportJobStatusStatus(enum.StrEnum):
    """
    Current status of the export job
    """

    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

    def visit(
        self,
        processing: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExportJobStatusStatus.PROCESSING:
            return processing()
        if self is ExportJobStatusStatus.COMPLETED:
            return completed()
        if self is ExportJobStatusStatus.FAILED:
            return failed()
