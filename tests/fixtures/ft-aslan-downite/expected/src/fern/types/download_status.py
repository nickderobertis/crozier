

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DownloadStatus(enum.StrEnum):
    PAUSED = "paused"
    DOWNLOADING = "downloading"
    COMPLETED = "completed"
    ERROR = "error"
    METADATA = "metadata"

    def visit(
        self,
        paused: typing.Callable[[], T_Result],
        downloading: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        metadata: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DownloadStatus.PAUSED:
            return paused()
        if self is DownloadStatus.DOWNLOADING:
            return downloading()
        if self is DownloadStatus.COMPLETED:
            return completed()
        if self is DownloadStatus.ERROR:
            return error()
        if self is DownloadStatus.METADATA:
            return metadata()
