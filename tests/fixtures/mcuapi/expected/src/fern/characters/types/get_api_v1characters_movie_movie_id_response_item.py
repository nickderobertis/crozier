

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.character import Character


class GetApiV1CharactersMovieMovieIdResponseItem(Character):
    role_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Character's role in the movie (main, supporting, cameo)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
