

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IndexingDocjoinerAnchorStatisticsPerDupStats(UniversalBaseModel):
    """
    ------------------------------------------------------------------------- The total number of anchors collected per dupforwarding (including the canonical itself). Includes additional data about redundant and offdomain counts and the last timestamp it was collected from.
    """

    anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="anchorCount"),
        pydantic.Field(alias="anchorCount", description="Count of anchors kept from forwarding."),
    ] = None
    """
    Count of anchors kept from forwarding.
    """

    collect_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="collectType"),
        pydantic.Field(
            alias="collectType",
            description="This is EcnCollectType in anchor-ecn-matcher.h for the latest ECN of this dup: - kCollectNormal = 0, // Normal collection. - kCollectUnforwarded = 1, // Forwarding leader docid match only. - kCollectWhitelisted = 2, // Collected anchors matching whitelist. - kCollectNone = 4 // Skipped ECN anchor cluster.",
        ),
    ] = None
    """
    This is EcnCollectType in anchor-ecn-matcher.h for the latest ECN of this dup: - kCollectNormal = 0, // Normal collection. - kCollectUnforwarded = 1, // Forwarding leader docid match only. - kCollectWhitelisted = 2, // Collected anchors matching whitelist. - kCollectNone = 4 // Skipped ECN anchor cluster.
    """

    dup_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dupUrl"),
        pydantic.Field(alias="dupUrl", description="If missing, the same as the canonical."),
    ] = None
    """
    If missing, the same as the canonical.
    """

    offdomain_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="offdomainAnchorCount"),
        pydantic.Field(alias="offdomainAnchorCount", description="Count of offdomain anchors."),
    ] = None
    """
    Count of offdomain anchors.
    """

    redundant_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="redundantAnchorCount"),
        pydantic.Field(alias="redundantAnchorCount", description="Count of redundant anchors."),
    ] = None
    """
    Count of redundant anchors.
    """

    scanned_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="scannedAnchorCount"),
        pydantic.Field(
            alias="scannedAnchorCount",
            description="The number of anchors being scanned from storage per dupforwarding.",
        ),
    ] = None
    """
    The number of anchors being scanned from storage per dupforwarding.
    """

    timestamp: typing.Optional[int] = pydantic.Field(default=None)
    """
    Walltime when this was scanned last.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
