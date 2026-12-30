

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class LibraryListTracksRequestSort(enum.StrEnum):
    ARTIST = "artist"
    TITLE = "title"
    BPM = "bpm"
    KEY = "key"
    GENRE = "genre"
    ENERGY = "energy"
    DURATION = "duration"
    RATING = "rating"
    FAVORITE = "favorite"
    BITRATE = "bitrate"
    YEAR = "year"
    ADDED_AT = "addedAt"

    def visit(
        self,
        artist: typing.Callable[[], T_Result],
        title: typing.Callable[[], T_Result],
        bpm: typing.Callable[[], T_Result],
        key: typing.Callable[[], T_Result],
        genre: typing.Callable[[], T_Result],
        energy: typing.Callable[[], T_Result],
        duration: typing.Callable[[], T_Result],
        rating: typing.Callable[[], T_Result],
        favorite: typing.Callable[[], T_Result],
        bitrate: typing.Callable[[], T_Result],
        year: typing.Callable[[], T_Result],
        added_at: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LibraryListTracksRequestSort.ARTIST:
            return artist()
        if self is LibraryListTracksRequestSort.TITLE:
            return title()
        if self is LibraryListTracksRequestSort.BPM:
            return bpm()
        if self is LibraryListTracksRequestSort.KEY:
            return key()
        if self is LibraryListTracksRequestSort.GENRE:
            return genre()
        if self is LibraryListTracksRequestSort.ENERGY:
            return energy()
        if self is LibraryListTracksRequestSort.DURATION:
            return duration()
        if self is LibraryListTracksRequestSort.RATING:
            return rating()
        if self is LibraryListTracksRequestSort.FAVORITE:
            return favorite()
        if self is LibraryListTracksRequestSort.BITRATE:
            return bitrate()
        if self is LibraryListTracksRequestSort.YEAR:
            return year()
        if self is LibraryListTracksRequestSort.ADDED_AT:
            return added_at()
