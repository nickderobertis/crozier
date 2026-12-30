

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ResearchScienceSearchVersionClusterInfo(UniversalBaseModel):
    """
    Stores the information about each cluster of versions. Versions are defined in go/s2-versioning. Next available tag: 4
    """

    index_in_version_cluster: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="indexInVersionCluster"),
        pydantic.Field(alias="indexInVersionCluster", description="Index of this dataset in its cluster of versions."),
    ] = None
    """
    Index of this dataset in its cluster of versions.
    """

    num_versions: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numVersions"),
        pydantic.Field(
            alias="numVersions",
            description="The number of versions in a Version Cluster. This is equivalent to cluster size.",
        ),
    ] = None
    """
    The number of versions in a Version Cluster. This is equivalent to cluster size.
    """

    version_cluster_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="versionClusterId"),
        pydantic.Field(
            alias="versionClusterId",
            description="A fingerprint id of the cluster of versions this dataset belongs to. This is a hash of a dataset_id in the cluster.",
        ),
    ] = None
    """
    A fingerprint id of the cluster of versions this dataset belongs to. This is a hash of a dataset_id in the cluster.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
