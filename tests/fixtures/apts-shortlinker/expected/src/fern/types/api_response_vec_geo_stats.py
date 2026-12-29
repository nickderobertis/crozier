

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .api_response_vec_geo_stats_data_item import ApiResponseVecGeoStatsDataItem


class ApiResponseVecGeoStats(UniversalBaseModel):
    code: int
    data: typing.Optional[typing.List[ApiResponseVecGeoStatsDataItem]] = None
    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
