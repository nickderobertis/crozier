

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CompleteStatusStatus(enum.StrEnum):
    COMPLETE = "complete"
    PROCESSING = "processing"
    ERROR = "error"

    def visit(
        self,
        complete: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CompleteStatusStatus.COMPLETE:
            return complete()
        if self is CompleteStatusStatus.PROCESSING:
            return processing()
        if self is CompleteStatusStatus.ERROR:
            return error()
