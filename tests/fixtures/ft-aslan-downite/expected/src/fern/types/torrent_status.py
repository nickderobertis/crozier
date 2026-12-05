

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TorrentStatus(enum.StrEnum):
    PAUSED = "paused"
    DOWNLOADING = "downloading"
    COMPLETED = "completed"
    SEEDING = "seeding"
    METADATA = "metadata"

    def visit(
        self,
        paused: typing.Callable[[], T_Result],
        downloading: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        seeding: typing.Callable[[], T_Result],
        metadata: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TorrentStatus.PAUSED:
            return paused()
        if self is TorrentStatus.DOWNLOADING:
            return downloading()
        if self is TorrentStatus.COMPLETED:
            return completed()
        if self is TorrentStatus.SEEDING:
            return seeding()
        if self is TorrentStatus.METADATA:
            return metadata()
