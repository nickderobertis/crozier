

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV1TitlesRequestType(enum.StrEnum):
    MOVIE = "movie"
    TVSHOW = "tvshow"

    def visit(self, movie: typing.Callable[[], T_Result], tvshow: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiV1TitlesRequestType.MOVIE:
            return movie()
        if self is GetApiV1TitlesRequestType.TVSHOW:
            return tvshow()
