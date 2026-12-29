

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .hungergames_v1season_result_entry import HungergamesV1SeasonResultEntry


class HungergamesV1GetSeasonLeaderboardResponse(UniversalBaseModel):
    entries: typing.Optional[typing.List[HungergamesV1SeasonResultEntry]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
