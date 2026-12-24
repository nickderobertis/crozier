

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_clusters_health_response_data_clusters_item_status import GetClustersHealthResponseDataClustersItemStatus


class GetClustersHealthResponseDataClustersItem(UniversalBaseModel):
    cluster_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="clusterId"), pydantic.Field(alias="clusterId")
    ] = None
    cluster_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clusterName"), pydantic.Field(alias="clusterName")
    ] = None
    health_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="healthScore"), pydantic.Field(alias="healthScore")
    ] = None
    status: typing.Optional[GetClustersHealthResponseDataClustersItemStatus] = None
    metrics: typing.Optional[typing.Dict[str, typing.Any]] = None
    issues: typing.Optional[typing.List[str]] = None
    recommendations: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
