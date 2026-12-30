

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MediaSyncResultStatusOne(enum.StrEnum):
    OFFLINE = "offline"
    SKIPPED = "skipped"

    def visit(self, offline: typing.Callable[[], T_Result], skipped: typing.Callable[[], T_Result]) -> T_Result:
        if self is MediaSyncResultStatusOne.OFFLINE:
            return offline()
        if self is MediaSyncResultStatusOne.SKIPPED:
            return skipped()
