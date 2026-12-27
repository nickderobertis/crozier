

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UpcomingItemType(enum.StrEnum):
    """
    Content type
    """

    MOVIE = "movie"
    TVSHOW = "tvshow"

    def visit(self, movie: typing.Callable[[], T_Result], tvshow: typing.Callable[[], T_Result]) -> T_Result:
        if self is UpcomingItemType.MOVIE:
            return movie()
        if self is UpcomingItemType.TVSHOW:
            return tvshow()
