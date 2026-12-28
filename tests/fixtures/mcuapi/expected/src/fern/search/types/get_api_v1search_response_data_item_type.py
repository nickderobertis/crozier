

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV1SearchResponseDataItemType(enum.StrEnum):
    """
    Content type discriminator
    """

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
        if self is GetApiV1SearchResponseDataItemType.MOVIE:
            return movie()
        if self is GetApiV1SearchResponseDataItemType.TVSHOW:
            return tvshow()
        if self is GetApiV1SearchResponseDataItemType.CHARACTER:
            return character()
        if self is GetApiV1SearchResponseDataItemType.PERSON:
            return person()
