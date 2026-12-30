

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .api_response_vec_referrer_stats_data_item import ApiResponseVecReferrerStatsDataItem


class ApiResponseVecReferrerStats(UniversalBaseModel):
    code: int
    data: typing.Optional[typing.List[ApiResponseVecReferrerStatsDataItem]] = None
    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
