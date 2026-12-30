

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ResearchScienceSearchReplica(UniversalBaseModel):
    """
    Stores the information about a dataset replica. Next ID: 5
    """

    catalog_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="catalogName"),
        pydantic.Field(alias="catalogName", description="The name of the catalog that the replica comes from."),
    ] = None
    """
    The name of the catalog that the replica comes from.
    """

    catalog_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="catalogUrl"),
        pydantic.Field(alias="catalogUrl", description="The url of the catalog that the replica comes from."),
    ] = None
    """
    The url of the catalog that the replica comes from.
    """

    index_in_cluster: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="indexInCluster"),
        pydantic.Field(alias="indexInCluster", description="The index of this replica in a cluster of replicas."),
    ] = None
    """
    The index of this replica in a cluster of replicas.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Url for the replica.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
