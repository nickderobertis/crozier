

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_collections_id_stats_response_data import GetCollectionsIdStatsResponseData


class GetCollectionsIdStatsResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    data: typing.Optional[GetCollectionsIdStatsResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
