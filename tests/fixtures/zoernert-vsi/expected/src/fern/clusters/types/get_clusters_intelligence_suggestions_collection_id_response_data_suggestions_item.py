

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_clusters_intelligence_suggestions_collection_id_response_data_suggestions_item_type import (
    GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItemType,
)


class GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItem(UniversalBaseModel):
    type: typing.Optional[GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItemType] = None
    cluster_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="clusterId"), pydantic.Field(alias="clusterId")
    ] = None
    cluster_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clusterName"), pydantic.Field(alias="clusterName")
    ] = None
    confidence: typing.Optional[float] = None
    reasoning: typing.Optional[str] = None
    suggested_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="suggestedName"), pydantic.Field(alias="suggestedName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
