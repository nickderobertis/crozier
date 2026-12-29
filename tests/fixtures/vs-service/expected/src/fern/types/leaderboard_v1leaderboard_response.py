

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .leaderboard_v1leaderboard_entry import LeaderboardV1LeaderboardEntry


class LeaderboardV1LeaderboardResponse(UniversalBaseModel):
    entries: typing.Optional[typing.List[LeaderboardV1LeaderboardEntry]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
