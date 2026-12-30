

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .character_response import CharacterResponse


class CharacterMutationResponse(UniversalBaseModel):
    """
    Result of creating or updating a character.
    """

    status: str
    character: typing.Optional[CharacterResponse] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
