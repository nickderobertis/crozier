

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PendingUploadStatus(enum.StrEnum):
    PROCESSING = "processing"
    AWAITING_SELECTION = "awaiting_selection"

    def visit(
        self, processing: typing.Callable[[], T_Result], awaiting_selection: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is PendingUploadStatus.PROCESSING:
            return processing()
        if self is PendingUploadStatus.AWAITING_SELECTION:
            return awaiting_selection()
