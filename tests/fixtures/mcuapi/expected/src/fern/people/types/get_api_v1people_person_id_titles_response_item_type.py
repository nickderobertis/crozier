

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV1PeoplePersonIdTitlesResponseItemType(enum.StrEnum):
    """
    Content type
    """

    MOVIE = "movie"
    TVSHOW = "tvshow"

    def visit(self, movie: typing.Callable[[], T_Result], tvshow: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiV1PeoplePersonIdTitlesResponseItemType.MOVIE:
            return movie()
        if self is GetApiV1PeoplePersonIdTitlesResponseItemType.TVSHOW:
            return tvshow()
