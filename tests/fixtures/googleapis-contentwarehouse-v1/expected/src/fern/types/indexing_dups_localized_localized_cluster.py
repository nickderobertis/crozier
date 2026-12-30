

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_dups_localized_localized_cluster_cluster import IndexingDupsLocalizedLocalizedClusterCluster
from .indexing_dups_localized_localized_cluster_document_language import (
    IndexingDupsLocalizedLocalizedClusterDocumentLanguage,
)
from .indexing_dups_localized_localized_cluster_link_based_cluster_info import (
    IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfo,
)
from .indexing_dups_localized_localized_cluster_target_link_sets import (
    IndexingDupsLocalizedLocalizedClusterTargetLinkSets,
)


class IndexingDupsLocalizedLocalizedCluster(UniversalBaseModel):
    boost_source_blocker: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="boostSourceBlocker"),
        pydantic.Field(
            alias="boostSourceBlocker",
            description="Defined as a source-blocker, a result which can be a boost target but should itself not be boosted (e.g. roboted documents). For more details on source and target blocking, please read through the code for quality/twiddler/impls/PROTECTED/local_result_twiddler_v2.cc",
        ),
    ] = None
    """
    Defined as a source-blocker, a result which can be a boost target but should itself not be boosted (e.g. roboted documents). For more details on source and target blocking, please read through the code for quality/twiddler/impls/PROTECTED/local_result_twiddler_v2.cc
    """

    cluster: typing.Optional[typing.List[IndexingDupsLocalizedLocalizedClusterCluster]] = None
    deprecated_hreflang_info: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfo],
        FieldMetadata(alias="deprecatedHreflangInfo"),
        pydantic.Field(
            alias="deprecatedHreflangInfo",
            description="Since July 2014 those two fiels are no longer populated, the data is stored in the TargetLinkSets instead. The deprecated fields contain values only for docs which have not been processed since July 2014.",
        ),
    ] = None
    """
    Since July 2014 those two fiels are no longer populated, the data is stored in the TargetLinkSets instead. The deprecated fields contain values only for docs which have not been processed since July 2014.
    """

    deprecated_outlinks_info: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfo],
        FieldMetadata(alias="deprecatedOutlinksInfo"),
        pydantic.Field(alias="deprecatedOutlinksInfo"),
    ] = None
    document_language: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterDocumentLanguage],
        FieldMetadata(alias="documentLanguage"),
        pydantic.Field(
            alias="documentLanguage",
            description="The language of this document (as detected by on-page language detection, not influenced by external anchor signals or other indirect conclusions).",
        ),
    ] = None
    """
    The language of this document (as detected by on-page language detection, not influenced by external anchor signals or other indirect conclusions).
    """

    hreflang_target_link: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterTargetLinkSets],
        FieldMetadata(alias="hreflangTargetLink"),
        pydantic.Field(alias="hreflangTargetLink"),
    ] = None
    inbody_target_link: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterTargetLinkSets],
        FieldMetadata(alias="inbodyTargetLink"),
        pydantic.Field(alias="inbodyTargetLink"),
    ] = None
    outlinks_target_link: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterTargetLinkSets],
        FieldMetadata(alias="outlinksTargetLink"),
        pydantic.Field(alias="outlinksTargetLink"),
    ] = None
    sitedup_rule_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="sitedupRuleId"),
        pydantic.Field(
            alias="sitedupRuleId",
            description="The list of Sitedup rule IDs for this specific URL. The value is only populated if the URL has at least one localized cluster fulfilling the following conditions: - spans more than one host - does not have filtering enabled due to other input (e.g. due to being a hreflang cluster).",
        ),
    ] = None
    """
    The list of Sitedup rule IDs for this specific URL. The value is only populated if the URL has at least one localized cluster fulfilling the following conditions: - spans more than one host - does not have filtering enabled due to other input (e.g. due to being a hreflang cluster).
    """

    warning_message: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="warningMessage"),
        pydantic.Field(
            alias="warningMessage",
            description="A warning indicator that a problem has occurred, e.g. cross-domain links being filtered early. The warning is just presented for debugging purposes.",
        ),
    ] = None
    """
    A warning indicator that a problem has occurred, e.g. cross-domain links being filtered early. The warning is just presented for debugging purposes.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
