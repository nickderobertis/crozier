

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .stats_v1online_stats_request_started_at import StatsV1OnlineStatsRequestStartedAt
from .stats_v1online_stats_request_stats_filter import StatsV1OnlineStatsRequestStatsFilter


class StatsV1OnlineStatsRequest(UniversalBaseModel):
    filter: StatsV1OnlineStatsRequestStatsFilter = pydantic.Field()
    """
    Stats filter. Service will return count sorted by provided filter.
    """

    started_at: typing.Optional[StatsV1OnlineStatsRequestStartedAt] = pydantic.Field(default=None)
    """
    Start time for filtering
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
