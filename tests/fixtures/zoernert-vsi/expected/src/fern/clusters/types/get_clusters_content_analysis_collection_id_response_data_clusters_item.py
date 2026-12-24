

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_clusters_content_analysis_collection_id_response_data_clusters_item_documents_item import (
    GetClustersContentAnalysisCollectionIdResponseDataClustersItemDocumentsItem,
)
from .get_clusters_content_analysis_collection_id_response_data_clusters_item_stats import (
    GetClustersContentAnalysisCollectionIdResponseDataClustersItemStats,
)


class GetClustersContentAnalysisCollectionIdResponseDataClustersItem(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    size: typing.Optional[int] = None
    documents: typing.Optional[
        typing.List[GetClustersContentAnalysisCollectionIdResponseDataClustersItemDocumentsItem]
    ] = None
    stats: typing.Optional[GetClustersContentAnalysisCollectionIdResponseDataClustersItemStats] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
