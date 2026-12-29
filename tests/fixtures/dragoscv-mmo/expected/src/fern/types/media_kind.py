

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MediaKind(enum.StrEnum):
    MOVIE = "movie"
    TV = "tv"

    def visit(self, movie: typing.Callable[[], T_Result], tv: typing.Callable[[], T_Result]) -> T_Result:
        if self is MediaKind.MOVIE:
            return movie()
        if self is MediaKind.TV:
            return tv()
