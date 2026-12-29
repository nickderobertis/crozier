

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .leaderboard_v1leaderboard_request_leaderboard_filter import LeaderboardV1LeaderboardRequestLeaderboardFilter


class LeaderboardV1LeaderboardRequest(UniversalBaseModel):
    filter: LeaderboardV1LeaderboardRequestLeaderboardFilter = pydantic.Field()
    """
    Leaderboard filter. Service will return entries sorted by provided filter.
    """

    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of entries to return.
     If unspecified, 25 entry will be returned.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
