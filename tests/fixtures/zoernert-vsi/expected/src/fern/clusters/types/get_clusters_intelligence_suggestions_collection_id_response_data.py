

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_clusters_intelligence_suggestions_collection_id_response_data_suggestions_item import (
    GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItem,
)


class GetClustersIntelligenceSuggestionsCollectionIdResponseData(UniversalBaseModel):
    collection_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="collectionId"), pydantic.Field(alias="collectionId")
    ] = None
    suggestions: typing.Optional[
        typing.List[GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItem]
    ] = None
    timestamp: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
