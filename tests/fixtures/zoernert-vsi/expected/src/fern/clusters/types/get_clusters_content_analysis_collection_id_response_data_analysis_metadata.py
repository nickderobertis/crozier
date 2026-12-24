

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetClustersContentAnalysisCollectionIdResponseDataAnalysisMetadata(UniversalBaseModel):
    clustering_method: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clusteringMethod"), pydantic.Field(alias="clusteringMethod")
    ] = None
    max_clusters: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxClusters"), pydantic.Field(alias="maxClusters")
    ] = None
    min_cluster_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="minClusterSize"), pydantic.Field(alias="minClusterSize")
    ] = None
    similarity_threshold: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="similarityThreshold"), pydantic.Field(alias="similarityThreshold")
    ] = None
    analyzed_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="analyzedAt"), pydantic.Field(alias="analyzedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
