

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class VideoSubsSearchRequestKind(enum.StrEnum):
    MOVIE = "movie"
    TV = "tv"

    def visit(self, movie: typing.Callable[[], T_Result], tv: typing.Callable[[], T_Result]) -> T_Result:
        if self is VideoSubsSearchRequestKind.MOVIE:
            return movie()
        if self is VideoSubsSearchRequestKind.TV:
            return tv()
