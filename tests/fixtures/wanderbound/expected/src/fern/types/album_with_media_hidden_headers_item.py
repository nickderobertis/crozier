

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlbumWithMediaHiddenHeadersItem(enum.StrEnum):
    COVER_FRONT = "cover-front"
    COVER_BACK = "cover-back"
    OVERVIEW = "overview"
    FULL_MAP = "full-map"

    def visit(
        self,
        cover_front: typing.Callable[[], T_Result],
        cover_back: typing.Callable[[], T_Result],
        overview: typing.Callable[[], T_Result],
        full_map: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlbumWithMediaHiddenHeadersItem.COVER_FRONT:
            return cover_front()
        if self is AlbumWithMediaHiddenHeadersItem.COVER_BACK:
            return cover_back()
        if self is AlbumWithMediaHiddenHeadersItem.OVERVIEW:
            return overview()
        if self is AlbumWithMediaHiddenHeadersItem.FULL_MAP:
            return full_map()
