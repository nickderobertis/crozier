

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .hungergames_v1season_reward_coins import HungergamesV1SeasonRewardCoins


class HungergamesV1SeasonReward(UniversalBaseModel):
    """
    SeasonReward maps a leaderboard rank to a coin reward amount.
    """

    rank: int = pydantic.Field()
    """
    1-based rank (1 = first place)
    """

    coins: HungergamesV1SeasonRewardCoins

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
