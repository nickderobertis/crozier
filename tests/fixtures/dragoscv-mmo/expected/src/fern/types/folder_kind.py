

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FolderKind(enum.StrEnum):
    MUSIC = "music"
    MOVIES = "movies"
    TV_SHOWS = "tv-shows"
    SAMPLES = "samples"
    RECORDINGS = "recordings"
    OTHER = "other"

    def visit(
        self,
        music: typing.Callable[[], T_Result],
        movies: typing.Callable[[], T_Result],
        tv_shows: typing.Callable[[], T_Result],
        samples: typing.Callable[[], T_Result],
        recordings: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FolderKind.MUSIC:
            return music()
        if self is FolderKind.MOVIES:
            return movies()
        if self is FolderKind.TV_SHOWS:
            return tv_shows()
        if self is FolderKind.SAMPLES:
            return samples()
        if self is FolderKind.RECORDINGS:
            return recordings()
        if self is FolderKind.OTHER:
            return other()
