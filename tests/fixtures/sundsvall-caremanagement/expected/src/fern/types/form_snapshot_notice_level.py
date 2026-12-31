

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FormSnapshotNoticeLevel(enum.StrEnum):
    """
    The notice level
    """

    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"

    def visit(
        self,
        info: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FormSnapshotNoticeLevel.INFO:
            return info()
        if self is FormSnapshotNoticeLevel.WARNING:
            return warning()
        if self is FormSnapshotNoticeLevel.ERROR:
            return error()
