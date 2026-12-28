

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.character import Character


class GetApiV1PeoplePersonIdCharactersResponseItem(Character):
    recast_order: typing.Optional[int] = pydantic.Field(default=None)
    """
    Position preserved from the character's played_by sequence; 1 is first-listed
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
