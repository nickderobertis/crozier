

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_docjoiner_anchor_phrase_spam_info import IndexingDocjoinerAnchorPhraseSpamInfo
from .indexing_docjoiner_anchor_spam_info import IndexingDocjoinerAnchorSpamInfo
from .indexing_docjoiner_anchor_statistics_per_dup_stats import IndexingDocjoinerAnchorStatisticsPerDupStats
from .indexing_docjoiner_anchor_statistics_redundant_anchor_info import (
    IndexingDocjoinerAnchorStatisticsRedundantAnchorInfo,
)
from .indexing_docjoiner_anchor_statistics_redundant_anchor_info_for_phrase_cap import (
    IndexingDocjoinerAnchorStatisticsRedundantAnchorInfoForPhraseCap,
)


class IndexingDocjoinerAnchorStatistics(UniversalBaseModel):
    """
    Statistics of the anchors in a docjoin. Next available tag ID: 63.
    """

    anchor_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="anchorCount"), pydantic.Field(alias="anchorCount")
    ] = None
    anchor_phrase_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="anchorPhraseCount"),
        pydantic.Field(
            alias="anchorPhraseCount",
            description="The number of unique anchor phrases. Capped by the constant kMaxAnchorPhraseCountInStats (=5000) defined in indexing/docjoiner/anchors/anchor-manager.cc.",
        ),
    ] = None
    """
    The number of unique anchor phrases. Capped by the constant kMaxAnchorPhraseCountInStats (=5000) defined in indexing/docjoiner/anchors/anchor-manager.cc.
    """

    anchor_spam_info: typing_extensions.Annotated[
        typing.Optional[IndexingDocjoinerAnchorSpamInfo],
        FieldMetadata(alias="anchorSpamInfo"),
        pydantic.Field(
            alias="anchorSpamInfo",
            description="This structure contains signals and penalties of AnchorSpamPenalizer. It replaces phrase_anchor_spam_info above, that is deprecated.",
        ),
    ] = None
    """
    This structure contains signals and penalties of AnchorSpamPenalizer. It replaces phrase_anchor_spam_info above, that is deprecated.
    """

    anchors_with_deduped_improvanchors: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="anchorsWithDedupedImprovanchors"),
        pydantic.Field(
            alias="anchorsWithDedupedImprovanchors",
            description="The number of anchors for which some ImprovAnchors phrases have been removed due to duplication within source org.",
        ),
    ] = None
    """
    The number of anchors for which some ImprovAnchors phrases have been removed due to duplication within source org.
    """

    badbacklinks_penalized: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="badbacklinksPenalized"),
        pydantic.Field(
            alias="badbacklinksPenalized",
            description="Whether this doc is penalized by BadBackLinks, in which case we should not use improvanchor score in mustang ascorer.",
        ),
    ] = None
    """
    Whether this doc is penalized by BadBackLinks, in which case we should not use improvanchor score in mustang ascorer.
    """

    base_anchor_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="baseAnchorCount"), pydantic.Field(alias="baseAnchorCount")
    ] = None
    base_offdomain_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="baseOffdomainAnchorCount"),
        pydantic.Field(alias="baseOffdomainAnchorCount"),
    ] = None
    dropped_homepage_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="droppedHomepageAnchorCount"),
        pydantic.Field(alias="droppedHomepageAnchorCount"),
    ] = None
    dropped_local_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="droppedLocalAnchorCount"),
        pydantic.Field(alias="droppedLocalAnchorCount"),
    ] = None
    dropped_non_local_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="droppedNonLocalAnchorCount"),
        pydantic.Field(alias="droppedNonLocalAnchorCount"),
    ] = None
    dropped_redundant_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="droppedRedundantAnchorCount"),
        pydantic.Field(
            alias="droppedRedundantAnchorCount",
            description="Sum of anchors_dropped in the repeated group RedundantAnchorInfo, but can go higher if the latter reaches the cap of kMaxRecordsToKeep. (indexing/docjoiner/anchors/anchor-loader.cc), currently 10,000",
        ),
    ] = None
    """
    Sum of anchors_dropped in the repeated group RedundantAnchorInfo, but can go higher if the latter reaches the cap of kMaxRecordsToKeep. (indexing/docjoiner/anchors/anchor-loader.cc), currently 10,000
    """

    fake_anchor_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="fakeAnchorCount"), pydantic.Field(alias="fakeAnchorCount")
    ] = None
    forwarded_anchor_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="forwardedAnchorCount"), pydantic.Field(alias="forwardedAnchorCount")
    ] = None
    forwarded_offdomain_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="forwardedOffdomainAnchorCount"),
        pydantic.Field(alias="forwardedOffdomainAnchorCount"),
    ] = None
    global_anchor_delta: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="globalAnchorDelta"),
        pydantic.Field(
            alias="globalAnchorDelta",
            description="Metric of number of changed global anchors computed as, size(union(previous, new) - intersection(previous, new)).",
        ),
    ] = None
    """
    Metric of number of changed global anchors computed as, size(union(previous, new) - intersection(previous, new)).
    """

    link_before_sitechange_tagged_anchors: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="linkBeforeSitechangeTaggedAnchors"),
        pydantic.Field(alias="linkBeforeSitechangeTaggedAnchors"),
    ] = None
    local_anchor_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="localAnchorCount"), pydantic.Field(alias="localAnchorCount")
    ] = None
    low_corpus_anchor_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lowCorpusAnchorCount"), pydantic.Field(alias="lowCorpusAnchorCount")
    ] = None
    low_corpus_offdomain_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lowCorpusOffdomainAnchorCount"),
        pydantic.Field(alias="lowCorpusOffdomainAnchorCount"),
    ] = None
    medium_corpus_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="mediumCorpusAnchorCount"),
        pydantic.Field(alias="mediumCorpusAnchorCount"),
    ] = None
    medium_corpus_offdomain_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="mediumCorpusOffdomainAnchorCount"),
        pydantic.Field(alias="mediumCorpusOffdomainAnchorCount"),
    ] = None
    min_domain_home_page_local_outdegree: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="minDomainHomePageLocalOutdegree"),
        pydantic.Field(
            alias="minDomainHomePageLocalOutdegree",
            description="Minimum local outdegree of all anchor sources that are domain home pages as well as on the same domain as the current target URL.",
        ),
    ] = None
    """
    Minimum local outdegree of all anchor sources that are domain home pages as well as on the same domain as the current target URL.
    """

    min_host_home_page_local_outdegree: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="minHostHomePageLocalOutdegree"),
        pydantic.Field(
            alias="minHostHomePageLocalOutdegree",
            description="Minimum local outdegree of all anchor sources that are host home pages as well as on the same host as the current target URL.",
        ),
    ] = None
    """
    Minimum local outdegree of all anchor sources that are host home pages as well as on the same host as the current target URL.
    """

    non_local_anchor_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="nonLocalAnchorCount"), pydantic.Field(alias="nonLocalAnchorCount")
    ] = None
    offdomain_anchor_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="offdomainAnchorCount"), pydantic.Field(alias="offdomainAnchorCount")
    ] = None
    ondomain_anchor_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="ondomainAnchorCount"), pydantic.Field(alias="ondomainAnchorCount")
    ] = None
    onsite_anchor_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="onsiteAnchorCount"), pydantic.Field(alias="onsiteAnchorCount")
    ] = None
    page_from_expired_tagged_anchors: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pageFromExpiredTaggedAnchors"),
        pydantic.Field(
            alias="pageFromExpiredTaggedAnchors", description="Set in SignalPenalizer::FillInAnchorStatistics."
        ),
    ] = None
    """
    Set in SignalPenalizer::FillInAnchorStatistics.
    """

    page_mismatch_tagged_anchors: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pageMismatchTaggedAnchors"),
        pydantic.Field(alias="pageMismatchTaggedAnchors"),
    ] = None
    penguin_early_anchor_protected: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="penguinEarlyAnchorProtected"),
        pydantic.Field(
            alias="penguinEarlyAnchorProtected", description="Doc is protected by goodness of early anchors."
        ),
    ] = None
    """
    Doc is protected by goodness of early anchors.
    """

    penguin_last_update: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="penguinLastUpdate"),
        pydantic.Field(
            alias="penguinLastUpdate",
            description="BEGIN: Penguin related fields. Timestamp when penguin scores were last updated. Measured in days since Jan. 1st 1995.",
        ),
    ] = None
    """
    BEGIN: Penguin related fields. Timestamp when penguin scores were last updated. Measured in days since Jan. 1st 1995.
    """

    penguin_penalty: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="penguinPenalty"),
        pydantic.Field(alias="penguinPenalty", description="Page-level penguin penalty (0 = good, 1 = bad)."),
    ] = None
    """
    Page-level penguin penalty (0 = good, 1 = bad).
    """

    penguin_too_many_sources: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="penguinTooManySources"),
        pydantic.Field(
            alias="penguinTooManySources",
            description="Doc not scored because it has too many anchor sources. END: Penguin related fields.",
        ),
    ] = None
    """
    Doc not scored because it has too many anchor sources. END: Penguin related fields.
    """

    perdupstats: typing.Optional[typing.List[IndexingDocjoinerAnchorStatisticsPerDupStats]] = None
    phrase_anchor_spam_info: typing_extensions.Annotated[
        typing.Optional[IndexingDocjoinerAnchorPhraseSpamInfo],
        FieldMetadata(alias="phraseAnchorSpamInfo"),
        pydantic.Field(
            alias="phraseAnchorSpamInfo",
            description="Following signals identify spike of spammy anchor phrases. Anchors created during the spike are tagged with LINK_SPAM_PHRASE_SPIKE.",
        ),
    ] = None
    """
    Following signals identify spike of spammy anchor phrases. Anchors created during the spike are tagged with LINK_SPAM_PHRASE_SPIKE.
    """

    redundant_anchor_for_phrase_cap_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="redundantAnchorForPhraseCapCount"),
        pydantic.Field(
            alias="redundantAnchorForPhraseCapCount",
            description="Total anchor dropped due to exceed per domain phrase cap. Equals to sum of anchors_dropped in the repeated group RedundantAnchorInfoForPhraseCap, but can go higher if the latter reaches the cap of kMaxDomainsToKeepForPhraseCap (indexing/docjoiner/anchors/anchor-loader.h), currently 1000.",
        ),
    ] = None
    """
    Total anchor dropped due to exceed per domain phrase cap. Equals to sum of anchors_dropped in the repeated group RedundantAnchorInfoForPhraseCap, but can go higher if the latter reaches the cap of kMaxDomainsToKeepForPhraseCap (indexing/docjoiner/anchors/anchor-loader.h), currently 1000.
    """

    redundantanchorinfo: typing.Optional[typing.List[IndexingDocjoinerAnchorStatisticsRedundantAnchorInfo]] = None
    redundantanchorinfoforphrasecap: typing.Optional[
        typing.List[IndexingDocjoinerAnchorStatisticsRedundantAnchorInfoForPhraseCap]
    ] = None
    scanned_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="scannedAnchorCount"),
        pydantic.Field(
            alias="scannedAnchorCount", description="The total number of anchors being scanned from storage."
        ),
    ] = None
    """
    The total number of anchors being scanned from storage.
    """

    skipped_accumulate: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="skippedAccumulate"),
        pydantic.Field(
            alias="skippedAccumulate",
            description="A count of the number of times anchor accumulation has been skipped for this document. Note: Only used when canonical.",
        ),
    ] = None
    """
    A count of the number of times anchor accumulation has been skipped for this document. Note: Only used when canonical.
    """

    skipped_or_reused_reason: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="skippedOrReusedReason"),
        pydantic.Field(
            alias="skippedOrReusedReason",
            description="Reason to skip accumulate, when skipped, or Reason for reprocessing when not skipped.",
        ),
    ] = None
    """
    Reason to skip accumulate, when skipped, or Reason for reprocessing when not skipped.
    """

    spam_log10odds: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="spamLog10Odds"),
        pydantic.Field(
            alias="spamLog10Odds",
            description="The log base 10 odds that this set of anchors exhibits spammy behavior. Computed in the AnchorLocalizer.",
        ),
    ] = None
    """
    The log base 10 odds that this set of anchors exhibits spammy behavior. Computed in the AnchorLocalizer.
    """

    timestamp: typing.Optional[int] = pydantic.Field(default=None)
    """
    Walltime of when anchors were accumulated last.
    """

    top_pr_offdomain_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="topPrOffdomainAnchorCount"),
        pydantic.Field(alias="topPrOffdomainAnchorCount"),
    ] = None
    top_pr_ondomain_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="topPrOndomainAnchorCount"),
        pydantic.Field(alias="topPrOndomainAnchorCount"),
    ] = None
    top_pr_onsite_anchor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="topPrOnsiteAnchorCount"),
        pydantic.Field(
            alias="topPrOnsiteAnchorCount",
            description="According to anchor quality bucket, anchor with pagrank > 51000 is the best anchor. anchors with pagerank < 47000 are all same.",
        ),
    ] = None
    """
    According to anchor quality bucket, anchor with pagrank > 51000 is the best anchor. anchors with pagerank < 47000 are all same.
    """

    total_domain_phrase_pairs_above_limit: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalDomainPhrasePairsAboveLimit"),
        pydantic.Field(
            alias="totalDomainPhrasePairsAboveLimit",
            description="The following should be equal to the size of the following repeated group, except that it can go higher than 10,000.",
        ),
    ] = None
    """
    The following should be equal to the size of the following repeated group, except that it can go higher than 10,000.
    """

    total_domain_phrase_pairs_seen_approx: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalDomainPhrasePairsSeenApprox"),
        pydantic.Field(
            alias="totalDomainPhrasePairsSeenApprox",
            description='Number of domain/phrase pairs in total -- i.e. how many anchors we would have if the domain/phrase cutoff was set to 1 instead of 200. This is "approx" for large anchor clusters because there can be double counting when the LRU cache forgets about rare domain/phrase pairs.',
        ),
    ] = None
    """
    Number of domain/phrase pairs in total -- i.e. how many anchors we would have if the domain/phrase cutoff was set to 1 instead of 200. This is "approx" for large anchor clusters because there can be double counting when the LRU cache forgets about rare domain/phrase pairs.
    """

    total_domains_above_phrase_cap: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalDomainsAbovePhraseCap"),
        pydantic.Field(
            alias="totalDomainsAbovePhraseCap",
            description="Number of domains above per domain phrase cap. We see too many phrases in the domains.",
        ),
    ] = None
    """
    Number of domains above per domain phrase cap. We see too many phrases in the domains.
    """

    total_domains_seen: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalDomainsSeen"),
        pydantic.Field(alias="totalDomainsSeen", description="Number of domains seen in total."),
    ] = None
    """
    Number of domains seen in total.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
