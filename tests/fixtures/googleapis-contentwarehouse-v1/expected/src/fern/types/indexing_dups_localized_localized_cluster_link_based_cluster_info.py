

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_dups_localized_localized_cluster_link_based_cluster_info_link_data import (
    IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfoLinkData,
)
from .indexing_dups_localized_localized_cluster_link_based_cluster_info_link_member import (
    IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfoLinkMember,
)


class IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfo(UniversalBaseModel):
    """
    ClusterInfo no longer being populated (they are the 'old' version of storing meta-information only available in old not-reprocessed documents, all documents processed since July 2014 use the 'TargetLinkSet' instead.
    """

    fp_outlinks: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fpOutlinks"),
        pydantic.Field(
            alias="fpOutlinks",
            description="A fingerprint of all outlink-URLs of this document that have been used as algorithmic input.",
        ),
    ] = None
    """
    A fingerprint of all outlink-URLs of this document that have been used as algorithmic input.
    """

    last_modified_input_timestamp_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastModifiedInputTimestampMs"),
        pydantic.Field(
            alias="lastModifiedInputTimestampMs",
            description="The last time the set of outgoing links of this document was modified. This is the input for our calculation.",
        ),
    ] = None
    """
    The last time the set of outgoing links of this document was modified. This is the input for our calculation.
    """

    last_processed_output_timestamp_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastProcessedOutputTimestampMs"),
        pydantic.Field(
            alias="lastProcessedOutputTimestampMs",
            description="The last time the cross-validation of the links was done. Between that last timestamp and now, only cached results have been used.",
        ),
    ] = None
    """
    The last time the cross-validation of the links was done. Between that last timestamp and now, only cached results have been used.
    """

    link_member: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfoLinkMember]],
        FieldMetadata(alias="linkMember"),
        pydantic.Field(
            alias="linkMember", description="All verified members of the cluster (including recursive inclusions)."
        ),
    ] = None
    """
    All verified members of the cluster (including recursive inclusions).
    """

    unvalidated_outlink: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfoLinkData]],
        FieldMetadata(alias="unvalidatedOutlink"),
        pydantic.Field(alias="unvalidatedOutlink"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
