

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nsr_versioned_item import NsrVersionedItem
from .pairwise_q_scoring_data import PairwiseQScoringData
from .pairwise_q_versioned_item import PairwiseQVersionedItem
from .quality_authority_topic_embeddings_versioned_item import QualityAuthorityTopicEmbeddingsVersionedItem
from .quality_nsr_experimental_nsr_team_data import QualityNsrExperimentalNsrTeamData
from .quality_nsr_experimental_nsr_team_wsj_data import QualityNsrExperimentalNsrTeamWsjData
from .quality_nsr_pq_data import QualityNsrPqData


class CompressedQualitySignals(UniversalBaseModel):
    """
    A message containing per doc signals that are compressed and included in Mustang and TeraGoogle. For TeraGoogle, this message is included in perdocdata which means it can be used in preliminary scoring. CAREFUL: For TeraGoogle, this data resides in very limited serving memory (Flash storage) for a huge number of documents. Next id: 42
    """

    anchor_mismatch_demotion: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="anchorMismatchDemotion"),
        pydantic.Field(
            alias="anchorMismatchDemotion",
            description="anchor_mismatch_demotion: converted from QualityBoost.mismatched.boost.",
        ),
    ] = None
    """
    anchor_mismatch_demotion: converted from QualityBoost.mismatched.boost.
    """

    authority_promotion: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="authorityPromotion"),
        pydantic.Field(
            alias="authorityPromotion", description="authority promotion: converted from QualityBoost.authority.boost"
        ),
    ] = None
    """
    authority promotion: converted from QualityBoost.authority.boost
    """

    baby_panda_demotion: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="babyPandaDemotion"),
        pydantic.Field(
            alias="babyPandaDemotion", description="baby_panda_demotion: converted from QualityBoost.rendered.boost."
        ),
    ] = None
    """
    baby_panda_demotion: converted from QualityBoost.rendered.boost.
    """

    baby_panda_v2demotion: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="babyPandaV2Demotion"),
        pydantic.Field(
            alias="babyPandaV2Demotion",
            description="New BabyPanda demotion, applied on top of Panda. This is meant to replace |baby_panda_demotion|.",
        ),
    ] = None
    """
    New BabyPanda demotion, applied on top of Panda. This is meant to replace |baby_panda_demotion|.
    """

    craps_absolute_host_signals: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="crapsAbsoluteHostSignals"),
        pydantic.Field(
            alias="crapsAbsoluteHostSignals",
            description="Impressions, unsquashed, host level, not to be used with compressed ratios. Not to be used in Pattern Data.",
        ),
    ] = None
    """
    Impressions, unsquashed, host level, not to be used with compressed ratios. Not to be used in Pattern Data.
    """

    craps_new_host_signals: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="crapsNewHostSignals"), pydantic.Field(alias="crapsNewHostSignals")
    ] = None
    craps_new_pattern_signals: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="crapsNewPatternSignals"),
        pydantic.Field(alias="crapsNewPatternSignals"),
    ] = None
    craps_new_url_signals: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="crapsNewUrlSignals"),
        pydantic.Field(
            alias="crapsNewUrlSignals",
            description="For craps_[url|pattern]_signals, please avoid accessing these fields directly, even in minor ways like checking has_craps_*. Instead, please use methods from quality/navboost/craps/craps-lossy-compression.h or talk to dice-team.",
        ),
    ] = None
    """
    For craps_[url|pattern]_signals, please avoid accessing these fields directly, even in minor ways like checking has_craps_*. Instead, please use methods from quality/navboost/craps/craps-lossy-compression.h or talk to dice-team.
    """

    craps_unscaled_ip_prior_bad_fraction: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="crapsUnscaledIpPriorBadFraction"),
        pydantic.Field(alias="crapsUnscaledIpPriorBadFraction"),
    ] = None
    exact_match_domain_demotion: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="exactMatchDomainDemotion"),
        pydantic.Field(
            alias="exactMatchDomainDemotion",
            description="Page quality signals converted from fields in proto QualityBoost in quality/q2/proto/quality-boost.proto. To save indexing space, we convert the float values in [0, 1] to integers in range [0, 1023] (use 10 bits). exact_match_domain_demotion: converted from QualityBoost.emd.boost.",
        ),
    ] = None
    """
    Page quality signals converted from fields in proto QualityBoost in quality/q2/proto/quality-boost.proto. To save indexing space, we convert the float values in [0, 1] to integers in range [0, 1023] (use 10 bits). exact_match_domain_demotion: converted from QualityBoost.emd.boost.
    """

    experimental_nsr_team_data: typing_extensions.Annotated[
        typing.Optional[QualityNsrExperimentalNsrTeamData],
        FieldMetadata(alias="experimentalNsrTeamData"),
        pydantic.Field(
            alias="experimentalNsrTeamData",
            description="This field is *not* propagated to shards, but it's populated at serving time by go/web-signal-joins (see b/207344056). See go/0DayLEs for details. This is only meant to be used during LEs, it should *not* be used for launches.",
        ),
    ] = None
    """
    This field is *not* propagated to shards, but it's populated at serving time by go/web-signal-joins (see b/207344056). See go/0DayLEs for details. This is only meant to be used during LEs, it should *not* be used for launches.
    """

    experimental_nsr_team_wsj_data: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityNsrExperimentalNsrTeamWsjData]],
        FieldMetadata(alias="experimentalNsrTeamWsjData"),
        pydantic.Field(
            alias="experimentalNsrTeamWsjData",
            description="This field is *not* propagated to shards, but it's populated at serving time by go/web-signal-joins (see b/207344056). See go/0DayLEs for details. This is only meant to be used during LEs, it should *not* be used for launches.",
        ),
    ] = None
    """
    This field is *not* propagated to shards, but it's populated at serving time by go/web-signal-joins (see b/207344056). See go/0DayLEs for details. This is only meant to be used during LEs, it should *not* be used for launches.
    """

    experimental_qstar_delta_signal: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="experimentalQstarDeltaSignal"),
        pydantic.Field(
            alias="experimentalQstarDeltaSignal",
            description="This field is *not* propagated to shards. It is meant to be populated at serving time using one of the versions present in the `experimental_nsr_team_wsj_data` field above (using the `ExperimentalNsrTeamDataOverridesParams` opti to populate it; see http://source/search?q=ExperimentalNsrTeamDataOverridesParams%20file:ascorer.proto). The purpose of this field is to be read by an experimental Q* component, in order to quickly run LEs with new delta components. See go/0DayLEs for details.",
        ),
    ] = None
    """
    This field is *not* propagated to shards. It is meant to be populated at serving time using one of the versions present in the `experimental_nsr_team_wsj_data` field above (using the `ExperimentalNsrTeamDataOverridesParams` opti to populate it; see http://source/search?q=ExperimentalNsrTeamDataOverridesParams%20file:ascorer.proto). The purpose of this field is to be read by an experimental Q* component, in order to quickly run LEs with new delta components. See go/0DayLEs for details.
    """

    experimental_qstar_signal: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="experimentalQstarSignal"),
        pydantic.Field(
            alias="experimentalQstarSignal",
            description="This field is *not* propagated to shards. It is meant to be populated at serving time using one of the versions present in the `experimental_nsr_team_wsj_data` field above (using the `ExperimentalNsrTeamDataOverridesParams` opti to populate it; see http://source/search?q=ExperimentalNsrTeamDataOverridesParams%20file:ascorer.proto). The purpose of this field is to be read by an experimental Q* component, in order to quickly run LEs with new components. See go/0DayLEs for details.",
        ),
    ] = None
    """
    This field is *not* propagated to shards. It is meant to be populated at serving time using one of the versions present in the `experimental_nsr_team_wsj_data` field above (using the `ExperimentalNsrTeamDataOverridesParams` opti to populate it; see http://source/search?q=ExperimentalNsrTeamDataOverridesParams%20file:ascorer.proto). The purpose of this field is to be read by an experimental Q* component, in order to quickly run LEs with new components. See go/0DayLEs for details.
    """

    experimental_qstar_site_signal: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="experimentalQstarSiteSignal"),
        pydantic.Field(
            alias="experimentalQstarSiteSignal",
            description="This field is *not* propagated to shards. It is meant to be populated at serving time using one of the versions present in the `experimental_nsr_team_wsj_data` field above (using the `ExperimentalNsrTeamDataOverridesParams` opti to populate it; see http://source/search?q=ExperimentalNsrTeamDataOverridesParams%20file:ascorer.proto). The purpose of this field is to be read by an experimental Q* component, in order to quickly run LEs with new site components. See go/0DayLEs for details.",
        ),
    ] = None
    """
    This field is *not* propagated to shards. It is meant to be populated at serving time using one of the versions present in the `experimental_nsr_team_wsj_data` field above (using the `ExperimentalNsrTeamDataOverridesParams` opti to populate it; see http://source/search?q=ExperimentalNsrTeamDataOverridesParams%20file:ascorer.proto). The purpose of this field is to be read by an experimental Q* component, in order to quickly run LEs with new site components. See go/0DayLEs for details.
    """

    low_quality: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lowQuality"),
        pydantic.Field(
            alias="lowQuality",
            description="S2V low quality score: converted from quality_nsr.NsrData, applied in Qstar. See quality_nsr::util::ConvertNsrDataToLowQuality.",
        ),
    ] = None
    """
    S2V low quality score: converted from quality_nsr.NsrData, applied in Qstar. See quality_nsr::util::ConvertNsrDataToLowQuality.
    """

    nav_demotion: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="navDemotion"),
        pydantic.Field(alias="navDemotion", description="nav_demotion: converted from QualityBoost.nav_demoted.boost."),
    ] = None
    """
    nav_demotion: converted from QualityBoost.nav_demoted.boost.
    """

    nsr_confidence: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="nsrConfidence"),
        pydantic.Field(alias="nsrConfidence", description="NSR confidence score: converted from quality_nsr.NsrData."),
    ] = None
    """
    NSR confidence score: converted from quality_nsr.NsrData.
    """

    nsr_override_bid: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="nsrOverrideBid"),
        pydantic.Field(alias="nsrOverrideBid", description="NSR override bid, used in Q* for emergency overrides."),
    ] = None
    """
    NSR override bid, used in Q* for emergency overrides.
    """

    nsr_versioned_data: typing_extensions.Annotated[
        typing.Optional[typing.List[NsrVersionedItem]],
        FieldMetadata(alias="nsrVersionedData"),
        pydantic.Field(
            alias="nsrVersionedData",
            description="Versioned NSR score to be used in continuous evaluation of the upcoming NSR version and assess quality impact on various slices.",
        ),
    ] = None
    """
    Versioned NSR score to be used in continuous evaluation of the upcoming NSR version and assess quality impact on various slices.
    """

    pairwiseq_scoring_data: typing_extensions.Annotated[
        typing.Optional[PairwiseQScoringData],
        FieldMetadata(alias="pairwiseqScoringData"),
        pydantic.Field(
            alias="pairwiseqScoringData",
            description="PairwiseQ data for QTJ. This field is *not* propagated to shards, but is populated at serving time by go/web-signal-joins. See b/175762140",
        ),
    ] = None
    """
    PairwiseQ data for QTJ. This field is *not* propagated to shards, but is populated at serving time by go/web-signal-joins. See b/175762140
    """

    pairwiseq_versioned_data: typing_extensions.Annotated[
        typing.Optional[typing.List[PairwiseQVersionedItem]],
        FieldMetadata(alias="pairwiseqVersionedData"),
        pydantic.Field(
            alias="pairwiseqVersionedData",
            description="Versioned PairwiseQ score to be used in continuous evaluation of the upcoming PairwiseQ versions and assess quality impact on various slices.",
        ),
    ] = None
    """
    Versioned PairwiseQ score to be used in continuous evaluation of the upcoming PairwiseQ versions and assess quality impact on various slices.
    """

    panda_demotion: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pandaDemotion"),
        pydantic.Field(
            alias="pandaDemotion",
            description="This is the encoding of Panda fields in the proto SiteQualityFeatures in quality/q2/proto/site_quality_features.proto. The encoding/decoding is performed using functions from quality_coati::coati_util.",
        ),
    ] = None
    """
    This is the encoding of Panda fields in the proto SiteQualityFeatures in quality/q2/proto/site_quality_features.proto. The encoding/decoding is performed using functions from quality_coati::coati_util.
    """

    pq_data: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pqData"),
        pydantic.Field(alias="pqData", description="Encoded page-level PQ signals."),
    ] = None
    """
    Encoded page-level PQ signals.
    """

    pq_data_proto: typing_extensions.Annotated[
        typing.Optional[QualityNsrPqData],
        FieldMetadata(alias="pqDataProto"),
        pydantic.Field(
            alias="pqDataProto", description="Stripped page-level signals, not present in the encoded field 'pq_data'."
        ),
    ] = None
    """
    Stripped page-level signals, not present in the encoded field 'pq_data'.
    """

    product_review_p_demote_page: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="productReviewPDemotePage"),
        pydantic.Field(alias="productReviewPDemotePage"),
    ] = None
    product_review_p_demote_site: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="productReviewPDemoteSite"),
        pydantic.Field(
            alias="productReviewPDemoteSite",
            description="Product review demotion/promotion confidences. (Times 1000 and floored)",
        ),
    ] = None
    """
    Product review demotion/promotion confidences. (Times 1000 and floored)
    """

    product_review_p_promote_page: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="productReviewPPromotePage"),
        pydantic.Field(alias="productReviewPPromotePage"),
    ] = None
    product_review_p_promote_site: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="productReviewPPromoteSite"),
        pydantic.Field(alias="productReviewPPromoteSite"),
    ] = None
    product_review_p_review_page: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="productReviewPReviewPage"),
        pydantic.Field(
            alias="productReviewPReviewPage",
            description="Fields product_review_p_review_page and product_review_p_uhq_page are for promoting/demoting HQ/LQ review pages in NGS. See go/pr-boosts for details. The possibility of a page being a review page.",
        ),
    ] = None
    """
    Fields product_review_p_review_page and product_review_p_uhq_page are for promoting/demoting HQ/LQ review pages in NGS. See go/pr-boosts for details. The possibility of a page being a review page.
    """

    product_review_p_uhq_page: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="productReviewPUhqPage"),
        pydantic.Field(
            alias="productReviewPUhqPage", description="The possibility of a page being a high quality review page."
        ),
    ] = None
    """
    The possibility of a page being a high quality review page.
    """

    scamness: typing.Optional[int] = pydantic.Field(default=None)
    """
    Scam model score. Used as one of the web page quality qstar signals. Value range from 0 to 1023.
    """

    serp_demotion: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="serpDemotion"),
        pydantic.Field(alias="serpDemotion", description="serp demotion: applied in Qstar."),
    ] = None
    """
    serp demotion: applied in Qstar.
    """

    site_authority: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="siteAuthority"),
        pydantic.Field(
            alias="siteAuthority",
            description="site_authority: converted from quality_nsr.SiteAuthority, applied in Qstar.",
        ),
    ] = None
    """
    site_authority: converted from quality_nsr.SiteAuthority, applied in Qstar.
    """

    topic_embeddings_versioned_data: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityAuthorityTopicEmbeddingsVersionedItem]],
        FieldMetadata(alias="topicEmbeddingsVersionedData"),
        pydantic.Field(
            alias="topicEmbeddingsVersionedData",
            description="Versioned TopicEmbeddings data to be populated later into superroot / used directly in scorers.",
        ),
    ] = None
    """
    Versioned TopicEmbeddings data to be populated later into superroot / used directly in scorers.
    """

    unauthoritative_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="unauthoritativeScore"),
        pydantic.Field(
            alias="unauthoritativeScore",
            description="Unauthoritative score. Used as one of the web page quality qstar signals.",
        ),
    ] = None
    """
    Unauthoritative score. Used as one of the web page quality qstar signals.
    """

    vlq_nsr: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="vlqNsr"),
        pydantic.Field(
            alias="vlqNsr", description="NSR for low-quality videos, converted from quality_nsr.NsrData.vlq_nsr."
        ),
    ] = None
    """
    NSR for low-quality videos, converted from quality_nsr.NsrData.vlq_nsr.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
