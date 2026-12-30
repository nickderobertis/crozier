

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoThumbnailsThumbnailScoreThumbnailSet(enum.StrEnum):
    SET_UNKNOWN = "SET_UNKNOWN"
    SET_ONE = "SET_ONE"
    SET_TWO = "SET_TWO"
    SET_THREE = "SET_THREE"
    SET_DEFAULT = "SET_DEFAULT"

    def visit(
        self,
        set_unknown: typing.Callable[[], T_Result],
        set_one: typing.Callable[[], T_Result],
        set_two: typing.Callable[[], T_Result],
        set_three: typing.Callable[[], T_Result],
        set_default: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoThumbnailsThumbnailScoreThumbnailSet.SET_UNKNOWN:
            return set_unknown()
        if self is VideoThumbnailsThumbnailScoreThumbnailSet.SET_ONE:
            return set_one()
        if self is VideoThumbnailsThumbnailScoreThumbnailSet.SET_TWO:
            return set_two()
        if self is VideoThumbnailsThumbnailScoreThumbnailSet.SET_THREE:
            return set_three()
        if self is VideoThumbnailsThumbnailScoreThumbnailSet.SET_DEFAULT:
            return set_default()
