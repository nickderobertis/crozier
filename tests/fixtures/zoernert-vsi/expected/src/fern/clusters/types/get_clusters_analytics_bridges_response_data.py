

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_clusters_analytics_bridges_response_data_bridge_documents_item import (
    GetClustersAnalyticsBridgesResponseDataBridgeDocumentsItem,
)


class GetClustersAnalyticsBridgesResponseData(UniversalBaseModel):
    bridge_documents: typing_extensions.Annotated[
        typing.Optional[typing.List[GetClustersAnalyticsBridgesResponseDataBridgeDocumentsItem]],
        FieldMetadata(alias="bridgeDocuments"),
        pydantic.Field(alias="bridgeDocuments"),
    ] = None
    analysis: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
