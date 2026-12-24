

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_clusters_health_response_data_clusters_item import GetClustersHealthResponseDataClustersItem


class GetClustersHealthResponseData(UniversalBaseModel):
    health_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="healthScore"), pydantic.Field(alias="healthScore")
    ] = None
    clusters: typing.Optional[typing.List[GetClustersHealthResponseDataClustersItem]] = None
    recommendations: typing.Optional[typing.List[str]] = None
    action_items: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Any]],
        FieldMetadata(alias="actionItems"),
        pydantic.Field(alias="actionItems"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
