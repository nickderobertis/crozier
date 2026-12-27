

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV1SearchRequestType(enum.StrEnum):
    MOVIE = "movie"
    TVSHOW = "tvshow"
    CHARACTER = "character"
    PERSON = "person"

    def visit(
        self,
        movie: typing.Callable[[], T_Result],
        tvshow: typing.Callable[[], T_Result],
        character: typing.Callable[[], T_Result],
        person: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV1SearchRequestType.MOVIE:
            return movie()
        if self is GetApiV1SearchRequestType.TVSHOW:
            return tvshow()
        if self is GetApiV1SearchRequestType.CHARACTER:
            return character()
        if self is GetApiV1SearchRequestType.PERSON:
            return person()
