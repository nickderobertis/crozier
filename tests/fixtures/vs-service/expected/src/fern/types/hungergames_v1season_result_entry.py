

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .hungergames_v1season_result_entry_reward_coins import HungergamesV1SeasonResultEntryRewardCoins


class HungergamesV1SeasonResultEntry(UniversalBaseModel):
    """
    SeasonResultEntry is the archived standing of a player at the end of a season.
    """

    player_id: typing.Optional[str] = None
    player_name: typing.Optional[str] = None
    elo: typing.Optional[int] = None
    wins: typing.Optional[int] = None
    kills: typing.Optional[int] = None
    rank: typing.Optional[int] = None
    reward_coins: typing.Optional[HungergamesV1SeasonResultEntryRewardCoins] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
