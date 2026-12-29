

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HungergamesV1LeaderboardEntry(UniversalBaseModel):
    player_id: typing.Optional[str] = None
    player_name: typing.Optional[str] = None
    elo: typing.Optional[int] = None
    wins: typing.Optional[int] = None
    kills: typing.Optional[int] = None
    rank: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
