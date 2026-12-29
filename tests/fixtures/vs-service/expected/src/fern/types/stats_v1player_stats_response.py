

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .stats_v1player_stats_response_last_online import StatsV1PlayerStatsResponseLastOnline


class StatsV1PlayerStatsResponse(UniversalBaseModel):
    name: typing.Optional[str] = None
    death_count: typing.Optional[int] = None
    hours_played: typing.Optional[float] = None
    last_online: typing.Optional[StatsV1PlayerStatsResponseLastOnline] = None
    players_killed: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
