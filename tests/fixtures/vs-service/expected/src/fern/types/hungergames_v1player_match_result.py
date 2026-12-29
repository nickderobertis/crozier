

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HungergamesV1PlayerMatchResult(UniversalBaseModel):
    """
    PlayerMatchResult represents a single player's result in a match.
    """

    player_id: str
    player_name: str
    place: int = pydantic.Field()
    """
    1-based placement; 1 = winner
    """

    kills: typing.Optional[int] = pydantic.Field(default=None)
    """
    Kills scored during the match
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
