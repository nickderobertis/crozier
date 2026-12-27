

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV1UpcomingRequestType(enum.StrEnum):
    MOVIE = "movie"
    TVSHOW = "tvshow"

    def visit(self, movie: typing.Callable[[], T_Result], tvshow: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiV1UpcomingRequestType.MOVIE:
            return movie()
        if self is GetApiV1UpcomingRequestType.TVSHOW:
            return tvshow()
