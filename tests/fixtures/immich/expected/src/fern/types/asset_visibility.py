

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetVisibility(enum.StrEnum):
    """
    Asset visibility
    """

    ARCHIVE = "archive"
    TIMELINE = "timeline"
    HIDDEN = "hidden"
    LOCKED = "locked"

    def visit(
        self,
        archive: typing.Callable[[], T_Result],
        timeline: typing.Callable[[], T_Result],
        hidden: typing.Callable[[], T_Result],
        locked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetVisibility.ARCHIVE:
            return archive()
        if self is AssetVisibility.TIMELINE:
            return timeline()
        if self is AssetVisibility.HIDDEN:
            return hidden()
        if self is AssetVisibility.LOCKED:
            return locked()
