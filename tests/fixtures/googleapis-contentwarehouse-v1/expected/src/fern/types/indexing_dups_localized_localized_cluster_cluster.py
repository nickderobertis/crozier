

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_dups_localized_localized_cluster_cluster_cluster_type import (
    IndexingDupsLocalizedLocalizedClusterClusterClusterType,
)
from .indexing_dups_localized_localized_cluster_cluster_language import (
    IndexingDupsLocalizedLocalizedClusterClusterLanguage,
)


class IndexingDupsLocalizedLocalizedClusterCluster(UniversalBaseModel):
    cluster_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clusterId"),
        pydantic.Field(alias="clusterId", description="The cluster id, a unique int64 id for the cluster."),
    ] = None
    """
    The cluster id, a unique int64 id for the cluster.
    """

    cluster_type: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterClusterClusterType],
        FieldMetadata(alias="clusterType"),
        pydantic.Field(alias="clusterType"),
    ] = None
    deprecated_debug_info: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="deprecatedDebugInfo"),
        pydantic.Field(
            alias="deprecatedDebugInfo",
            description="Debug Info being attached to each cluster, to understand how it was created. That info is stored in Alexandria, but not available during serving.",
        ),
    ] = None
    """
    Debug Info being attached to each cluster, to understand how it was created. That info is stored in Alexandria, but not available during serving.
    """

    filtering_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="filteringEnabled"),
        pydantic.Field(
            alias="filteringEnabled",
            description="Indicates that filtering can be applied on the category (if many results of one cluster show up on the SERP, only one should be kept).",
        ),
    ] = None
    """
    Indicates that filtering can be applied on the category (if many results of one cluster show up on the SERP, only one should be kept).
    """

    language: typing.Optional[IndexingDupsLocalizedLocalizedClusterClusterLanguage] = pydantic.Field(default=None)
    """
    The language as represented by the URL, e.g. 'use this document on the cluster for German queries'.
    """

    region_code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="regionCode"),
        pydantic.Field(
            alias="regionCode",
            description="Same as language, except for the country. This is the Stable Region Code. This value may be UNKNOWN even though the URL region code is known, namely when the known region code was the main region for the language and for that language no other region is specified (e.g. de-DE being the only german variation). Unknown Region Code",
        ),
    ] = None
    """
    Same as language, except for the country. This is the Stable Region Code. This value may be UNKNOWN even though the URL region code is known, namely when the known region code was the main region for the language and for that language no other region is specified (e.g. de-DE being the only german variation). Unknown Region Code
    """

    url_region_code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="urlRegionCode"),
        pydantic.Field(
            alias="urlRegionCode",
            description="Similar to region_code, but always has the value filled in if known. Unknown Region Code",
        ),
    ] = None
    """
    Similar to region_code, but always has the value filled in if known. Unknown Region Code
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
