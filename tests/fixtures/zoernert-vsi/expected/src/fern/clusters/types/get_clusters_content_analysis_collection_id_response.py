

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_clusters_content_analysis_collection_id_response_data import (
    GetClustersContentAnalysisCollectionIdResponseData,
)


class GetClustersContentAnalysisCollectionIdResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    data: typing.Optional[GetClustersContentAnalysisCollectionIdResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
