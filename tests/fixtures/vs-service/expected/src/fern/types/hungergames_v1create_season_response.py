

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .hungergames_v1season_info import HungergamesV1SeasonInfo


class HungergamesV1CreateSeasonResponse(UniversalBaseModel):
    season: typing.Optional[HungergamesV1SeasonInfo] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
