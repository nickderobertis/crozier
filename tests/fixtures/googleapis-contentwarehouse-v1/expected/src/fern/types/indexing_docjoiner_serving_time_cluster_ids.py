

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_docjoiner_serving_time_cluster_id import IndexingDocjoinerServingTimeClusterId


class IndexingDocjoinerServingTimeClusterIds(UniversalBaseModel):
    """
    This message contains a set of cluster ids used to de-dup at serving time. A document could be clustered into different clusters according to different properties.
    """

    cluster_id: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexingDocjoinerServingTimeClusterId]],
        FieldMetadata(alias="clusterId"),
        pydantic.Field(alias="clusterId", description="The exact cluster metadata for each individual cluster if any."),
    ] = None
    """
    The exact cluster metadata for each individual cluster if any.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
