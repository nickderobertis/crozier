

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class VideoSubsDownloadRequestProvider(enum.StrEnum):
    OPENSUBTITLES = "opensubtitles"

    def visit(self, opensubtitles: typing.Callable[[], T_Result]) -> T_Result:
        if self is VideoSubsDownloadRequestProvider.OPENSUBTITLES:
            return opensubtitles()
