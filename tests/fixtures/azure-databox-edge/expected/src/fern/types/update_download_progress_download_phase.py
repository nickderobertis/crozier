

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateDownloadProgressDownloadPhase(enum.StrEnum):
    """
    The download phase.
    """

    UNKNOWN = "Unknown"
    INITIALIZING = "Initializing"
    DOWNLOADING = "Downloading"
    VERIFYING = "Verifying"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        initializing: typing.Callable[[], T_Result],
        downloading: typing.Callable[[], T_Result],
        verifying: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdateDownloadProgressDownloadPhase.UNKNOWN:
            return unknown()
        if self is UpdateDownloadProgressDownloadPhase.INITIALIZING:
            return initializing()
        if self is UpdateDownloadProgressDownloadPhase.DOWNLOADING:
            return downloading()
        if self is UpdateDownloadProgressDownloadPhase.VERIFYING:
            return verifying()
