

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class QualityViewsExtractionClusterInfo(UniversalBaseModel):
    """
    Stores cluster scoring information for an entity Next Id: 6
    """

    cluster_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clusterId"),
        pydantic.Field(
            alias="clusterId", description="The cluster_id represents the id of the set entity that WebRef provides."
        ),
    ] = None
    """
    The cluster_id represents the id of the set entity that WebRef provides.
    """

    cluster_set_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="clusterSetScore"),
        pydantic.Field(alias="clusterSetScore", description="Cluster set qref confidence score."),
    ] = None
    """
    Cluster set qref confidence score.
    """

    cluster_sibling_mid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="clusterSiblingMid"),
        pydantic.Field(
            alias="clusterSiblingMid",
            description="The mids of cluster members that are part of the same cluster. Note that cluster members may end up having their own interpretation (EntityInfo which includes a ClusterInfo) or not (eg because they do not explain the full query, and so aqua does not output an interpretation for them). The latter case (a cluster member is output only as part of this field), is equivalent to its score being 0.",
        ),
    ] = None
    """
    The mids of cluster members that are part of the same cluster. Note that cluster members may end up having their own interpretation (EntityInfo which includes a ClusterInfo) or not (eg because they do not explain the full query, and so aqua does not output an interpretation for them). The latter case (a cluster member is output only as part of this field), is equivalent to its score being 0.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    The score represents the score of the entity within the cluster.
    """

    sub_cluster: typing_extensions.Annotated[
        typing.Optional[typing.List["QualityViewsExtractionClusterInfo"]],
        FieldMetadata(alias="subCluster"),
        pydantic.Field(alias="subCluster"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(QualityViewsExtractionClusterInfo)
