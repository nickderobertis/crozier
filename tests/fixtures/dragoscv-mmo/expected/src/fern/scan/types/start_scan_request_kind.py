

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class StartScanRequestKind(enum.StrEnum):
    MUSIC = "music"
    MOVIES = "movies"
    TV_SHOWS = "tv-shows"
    DOWNLOADS = "downloads"

    def visit(
        self,
        music: typing.Callable[[], T_Result],
        movies: typing.Callable[[], T_Result],
        tv_shows: typing.Callable[[], T_Result],
        downloads: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StartScanRequestKind.MUSIC:
            return music()
        if self is StartScanRequestKind.MOVIES:
            return movies()
        if self is StartScanRequestKind.TV_SHOWS:
            return tv_shows()
        if self is StartScanRequestKind.DOWNLOADS:
            return downloads()
