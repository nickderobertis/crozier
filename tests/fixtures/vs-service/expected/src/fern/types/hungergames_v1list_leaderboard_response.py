

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .hungergames_v1leaderboard_entry import HungergamesV1LeaderboardEntry


class HungergamesV1ListLeaderboardResponse(UniversalBaseModel):
    entries: typing.Optional[typing.List[HungergamesV1LeaderboardEntry]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
