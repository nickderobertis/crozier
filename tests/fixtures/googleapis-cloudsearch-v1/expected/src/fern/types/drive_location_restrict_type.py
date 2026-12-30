

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DriveLocationRestrictType(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    TRASHED = "TRASHED"
    STARRED = "STARRED"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        trashed: typing.Callable[[], T_Result],
        starred: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DriveLocationRestrictType.UNSPECIFIED:
            return unspecified()
        if self is DriveLocationRestrictType.TRASHED:
            return trashed()
        if self is DriveLocationRestrictType.STARRED:
            return starred()
