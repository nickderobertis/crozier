

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_clusters_analytics_bridges_response_data import GetClustersAnalyticsBridgesResponseData


class GetClustersAnalyticsBridgesResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    data: typing.Optional[GetClustersAnalyticsBridgesResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
