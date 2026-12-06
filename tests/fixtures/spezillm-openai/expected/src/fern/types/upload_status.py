

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UploadStatus(enum.StrEnum):
    """
    The status of the Upload.
    """

    PENDING = "pending"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    EXPIRED = "expired"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UploadStatus.PENDING:
            return pending()
        if self is UploadStatus.COMPLETED:
            return completed()
        if self is UploadStatus.CANCELLED:
            return cancelled()
        if self is UploadStatus.EXPIRED:
            return expired()
