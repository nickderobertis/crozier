

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_clusters_health_response_data import GetClustersHealthResponseData


class GetClustersHealthResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    data: typing.Optional[GetClustersHealthResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
