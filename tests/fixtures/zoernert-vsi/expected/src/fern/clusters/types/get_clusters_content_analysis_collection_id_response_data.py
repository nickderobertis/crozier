

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_clusters_content_analysis_collection_id_response_data_analysis_metadata import (
    GetClustersContentAnalysisCollectionIdResponseDataAnalysisMetadata,
)
from .get_clusters_content_analysis_collection_id_response_data_clusters_item import (
    GetClustersContentAnalysisCollectionIdResponseDataClustersItem,
)


class GetClustersContentAnalysisCollectionIdResponseData(UniversalBaseModel):
    collection_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="collectionId"), pydantic.Field(alias="collectionId")
    ] = None
    total_documents: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalDocuments"), pydantic.Field(alias="totalDocuments")
    ] = None
    clusters: typing.Optional[typing.List[GetClustersContentAnalysisCollectionIdResponseDataClustersItem]] = None
    analysis_metadata: typing_extensions.Annotated[
        typing.Optional[GetClustersContentAnalysisCollectionIdResponseDataAnalysisMetadata],
        FieldMetadata(alias="analysisMetadata"),
        pydantic.Field(alias="analysisMetadata"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
