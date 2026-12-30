

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CrowdingPerDocDataNewsCluster(UniversalBaseModel):
    """
    For crowding in news we need to keep data about the last X clustering iterations around.
    """

    cluster_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ClusterId"),
        pydantic.Field(alias="ClusterId", description="Fingerprint combination of all urls in a cluster"),
    ] = None
    """
    Fingerprint combination of all urls in a cluster
    """

    cluster_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ClusterSize"),
        pydantic.Field(
            alias="ClusterSize",
            description='This is the X in the "and X related >>" link on headlines and search results',
        ),
    ] = None
    """
    This is the X in the "and X related >>" link on headlines and search results
    """

    cluster_time_stamp: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ClusterTimeStamp"),
        pydantic.Field(
            alias="ClusterTimeStamp",
            description="When was this clustered (needed for keeping last X iterations around and discarding earlier ones)",
        ),
    ] = None
    """
    When was this clustered (needed for keeping last X iterations around and discarding earlier ones)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
