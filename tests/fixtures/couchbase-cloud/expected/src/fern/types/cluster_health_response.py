

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bucket_stats import BucketStats
from .cluster_health import ClusterHealth
from .cluster_status import ClusterStatus
from .node_stats import NodeStats


class ClusterHealthResponse(UniversalBaseModel):
    status: ClusterStatus
    health: ClusterHealth
    bucket_stats: typing_extensions.Annotated[
        typing.Optional[BucketStats], FieldMetadata(alias="bucketStats"), pydantic.Field(alias="bucketStats")
    ] = None
    node_stats: typing_extensions.Annotated[
        typing.Optional[NodeStats], FieldMetadata(alias="nodeStats"), pydantic.Field(alias="nodeStats")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
