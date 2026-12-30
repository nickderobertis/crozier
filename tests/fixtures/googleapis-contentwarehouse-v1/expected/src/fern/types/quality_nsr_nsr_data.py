

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_nsr_nsr_data_cluster_uplift import QualityNsrNsrDataClusterUplift
from .quality_nsr_nsr_data_metadata import QualityNsrNsrDataMetadata
from .quality_nsr_nsr_data_site_chunk_source import QualityNsrNsrDataSiteChunkSource
from .quality_nsr_nsr_versioned_data import QualityNsrNsrVersionedData
from .quality_nsr_versioned_float_signal import QualityNsrVersionedFloatSignal


class QualityNsrNsrData(UniversalBaseModel):
    """
    NOTE: When adding a new field to be propagated to Raffia check if NsrPatternSignalSpec needs to be updated. Next ID: 56
    """

    article_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="articleScore"),
        pydantic.Field(alias="articleScore", description="Score from article classification of the site."),
    ] = None
    """
    Score from article classification of the site.
    """

    article_score_v2: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="articleScoreV2"), pydantic.Field(alias="articleScoreV2")
    ] = None
    chard_encoded: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="chardEncoded"),
        pydantic.Field(
            alias="chardEncoded", description="Site-level chard score: site quality predictor based on content."
        ),
    ] = None
    """
    Site-level chard score: site quality predictor based on content.
    """

    chard_variance: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="chardVariance"), pydantic.Field(alias="chardVariance")
    ] = None
    chrome_in_total: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="chromeInTotal"),
        pydantic.Field(alias="chromeInTotal", description="Site-level Chrome views."),
    ] = None
    """
    Site-level Chrome views.
    """

    cluster_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="clusterId"),
        pydantic.Field(
            alias="clusterId",
            description="An id for defining clusters of sites. Used in ecosystem experiments (project Tundra).",
        ),
    ] = None
    """
    An id for defining clusters of sites. Used in ecosystem experiments (project Tundra).
    """

    cluster_uplift: typing_extensions.Annotated[
        typing.Optional[QualityNsrNsrDataClusterUplift],
        FieldMetadata(alias="clusterUplift"),
        pydantic.Field(alias="clusterUplift"),
    ] = None
    clutter_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="clutterScore"),
        pydantic.Field(
            alias="clutterScore",
            description="Delta site-level signal in Q* penalizing sites with a large number of distracting/annoying resources loaded by the site (see go/clutter-v0).",
        ),
    ] = None
    """
    Delta site-level signal in Q* penalizing sites with a large number of distracting/annoying resources loaded by the site (see go/clutter-v0).
    """

    clutter_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityNsrVersionedFloatSignal]],
        FieldMetadata(alias="clutterScores"),
        pydantic.Field(alias="clutterScores"),
    ] = None
    direct_frac: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="directFrac"), pydantic.Field(alias="directFrac")
    ] = None
    health_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="healthScore"),
        pydantic.Field(alias="healthScore", description="Categorical signals."),
    ] = None
    """
    Categorical signals.
    """

    host: typing.Optional[str] = None
    i18n_bucket: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="i18nBucket"),
        pydantic.Field(alias="i18nBucket", description="Currently corresponds to i18n_g42_bucket."),
    ] = None
    """
    Currently corresponds to i18n_g42_bucket.
    """

    impressions: typing.Optional[float] = pydantic.Field(default=None)
    """
    Site-level impressions.
    """

    is_covid_local_authority: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCovidLocalAuthority"),
        pydantic.Field(
            alias="isCovidLocalAuthority",
            description="Bit to determine whether the site has the local authority covid signal, as computed by go/covid-local-authority",
        ),
    ] = None
    """
    Bit to determine whether the site has the local authority covid signal, as computed by go/covid-local-authority
    """

    is_election_authority: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isElectionAuthority"),
        pydantic.Field(
            alias="isElectionAuthority",
            description="Bit to determine whether the site has the election authority signal, as computed by go/election-authority",
        ),
    ] = None
    """
    Bit to determine whether the site has the election authority signal, as computed by go/election-authority
    """

    is_video_focused_site: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isVideoFocusedSite"),
        pydantic.Field(
            alias="isVideoFocusedSite",
            description="Bit to determine whether the site has mostly video content, but is not hosted on any known video-hosting domains. Site is considered to be video-focused, if it has > 50% of the URLs with watch pages (with smoothing prior). ariane/4045246",
        ),
    ] = None
    """
    Bit to determine whether the site has mostly video content, but is not hosted on any known video-hosting domains. Site is considered to be video-focused, if it has > 50% of the URLs with watch pages (with smoothing prior). ariane/4045246
    """

    language: typing.Optional[int] = None
    large_org_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="largeOrgId"), pydantic.Field(alias="largeOrgId")
    ] = None
    locality_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="localityScore"),
        pydantic.Field(
            alias="localityScore",
            description="Locality score of the site, i.e. the locality component of the LocalAuthority signal (see go/pq-localauthority).",
        ),
    ] = None
    """
    Locality score of the site, i.e. the locality component of the LocalAuthority signal (see go/pq-localauthority).
    """

    metadata: typing.Optional[QualityNsrNsrDataMetadata] = None
    new_nsr: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="newNsr"),
        pydantic.Field(
            alias="newNsr",
            description="This field used as a temporary field for clean transitions when we need to roll out Q* and NSR changes simultaneously.",
        ),
    ] = None
    """
    This field used as a temporary field for clean transitions when we need to roll out Q* and NSR changes simultaneously.
    """

    nsr: typing.Optional[float] = None
    nsr_epoch: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nsrEpoch"),
        pydantic.Field(alias="nsrEpoch", description="The epoch from which this NSR value is coming from."),
    ] = None
    """
    The epoch from which this NSR value is coming from.
    """

    nsr_override_bid: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="nsrOverrideBid"),
        pydantic.Field(
            alias="nsrOverrideBid",
            description="This signal is used to unconditionally override NSR as a bid in Q*. Should only be used in case of emergency (see go/nsr-override-bid). To have any effect, the value should be present and greater than 0.001.",
        ),
    ] = None
    """
    This signal is used to unconditionally override NSR as a bid in Q*. Should only be used in case of emergency (see go/nsr-override-bid). To have any effect, the value should be present and greater than 0.001.
    """

    nsr_variance: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="nsrVariance"),
        pydantic.Field(alias="nsrVariance", description="NSR variance logodds [0, infinity)."),
    ] = None
    """
    NSR variance logodds [0, infinity).
    """

    nsrdata_from_fallback_pattern_key: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="nsrdataFromFallbackPatternKey"),
        pydantic.Field(
            alias="nsrdataFromFallbackPatternKey",
            description="If true indicates that we do not have NSR data computed for the chunk, and instead the data is coming from an average of other host chunks.",
        ),
    ] = None
    """
    If true indicates that we do not have NSR data computed for the chunk, and instead the data is coming from an average of other host chunks.
    """

    pnav: typing.Optional[float] = pydantic.Field(default=None)
    """
    Fractional signals.
    """

    pnav_clicks: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pnavClicks"),
        pydantic.Field(alias="pnavClicks", description="denominator for the pnav computation"),
    ] = None
    """
    denominator for the pnav computation
    """

    prior_adjusted_nsr: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityNsrVersionedFloatSignal]],
        FieldMetadata(alias="priorAdjustedNsr"),
        pydantic.Field(
            alias="priorAdjustedNsr",
            description="NSR - prior. Estimate of whether the site is above/below average NSR in its slice.",
        ),
    ] = None
    """
    NSR - prior. Estimate of whether the site is above/below average NSR in its slice.
    """

    secondary_site_chunk: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="secondarySiteChunk"),
        pydantic.Field(
            alias="secondarySiteChunk",
            description="Secondary NSR sitechunk. When present, it provides more granular chunking than primary sitechunks (see quality/nsr/util/sitechunker.h for details).",
        ),
    ] = None
    """
    Secondary NSR sitechunk. When present, it provides more granular chunking than primary sitechunks (see quality/nsr/util/sitechunker.h for details).
    """

    shopping_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="shoppingScore"), pydantic.Field(alias="shoppingScore")
    ] = None
    site_autopilot_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="siteAutopilotScore"),
        pydantic.Field(
            alias="siteAutopilotScore", description="Aggregated value of url autopilot scores for this sitechunk."
        ),
    ] = None
    """
    Aggregated value of url autopilot scores for this sitechunk.
    """

    site_chunk: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="siteChunk"),
        pydantic.Field(
            alias="siteChunk",
            description="Primary NSR sitechunk. In most of the cases it's same as HOST_LEVEL_V3 sitechunked canonical url of the document. In rare, but important cases it's based on page markup (see quality/nsr/util/sitechunker.h for details).",
        ),
    ] = None
    """
    Primary NSR sitechunk. In most of the cases it's same as HOST_LEVEL_V3 sitechunked canonical url of the document. In rare, but important cases it's based on page markup (see quality/nsr/util/sitechunker.h for details).
    """

    site_chunk_source: typing_extensions.Annotated[
        typing.Optional[QualityNsrNsrDataSiteChunkSource],
        FieldMetadata(alias="siteChunkSource"),
        pydantic.Field(alias="siteChunkSource", description="These are only annotated in the Goldmine NSR annotator."),
    ] = None
    """
    These are only annotated in the Goldmine NSR annotator.
    """

    site_link_in: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="siteLinkIn"),
        pydantic.Field(alias="siteLinkIn", description="Average value of the site_link_in for pages in the sitechunk."),
    ] = None
    """
    Average value of the site_link_in for pages in the sitechunk.
    """

    site_link_out: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="siteLinkOut"),
        pydantic.Field(alias="siteLinkOut", description="Aggregated value of url link out scores for this sitechunk."),
    ] = None
    """
    Aggregated value of url link out scores for this sitechunk.
    """

    site_pr: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="sitePr"), pydantic.Field(alias="sitePr")
    ] = None
    site_quality_stddev: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="siteQualityStddev"),
        pydantic.Field(
            alias="siteQualityStddev",
            description="Estimate of site's PQ rating stddev--spread of the page-level PQ ratings of a site. Note this is different from nsr_variance which predicts error of NSR itself from the aggregated site-level rating.",
        ),
    ] = None
    """
    Estimate of site's PQ rating stddev--spread of the page-level PQ ratings of a site. Note this is different from nsr_variance which predicts error of NSR itself from the aggregated site-level rating.
    """

    site_quality_stddevs: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityNsrVersionedFloatSignal]],
        FieldMetadata(alias="siteQualityStddevs"),
        pydantic.Field(alias="siteQualityStddevs"),
    ] = None
    small_personal_site: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="smallPersonalSite"),
        pydantic.Field(
            alias="smallPersonalSite",
            description="Score of small personal site promotion go/promoting-personal-blogs-v1",
        ),
    ] = None
    """
    Score of small personal site promotion go/promoting-personal-blogs-v1
    """

    spambrain_lavc_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="spambrainLavcScore"),
        pydantic.Field(
            alias="spambrainLavcScore",
            description="The SpamBrain LAVC score, as of July 2022. See more information at go/cloverfield-lavc-deck.",
        ),
    ] = None
    """
    The SpamBrain LAVC score, as of July 2022. See more information at go/cloverfield-lavc-deck.
    """

    spambrain_lavc_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityNsrVersionedFloatSignal]],
        FieldMetadata(alias="spambrainLavcScores"),
        pydantic.Field(alias="spambrainLavcScores"),
    ] = None
    tofu: typing.Optional[float] = pydantic.Field(default=None)
    """
    Site-level tofu score: site quality predictor based on content.
    """

    ugc_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="ugcScore"), pydantic.Field(alias="ugcScore")
    ] = None
    url: typing.Optional[str] = None
    versioned_data: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityNsrNsrVersionedData]],
        FieldMetadata(alias="versionedData"),
        pydantic.Field(
            alias="versionedData", description="Versioned map of NSR values for experimenting with the next release."
        ),
    ] = None
    """
    Versioned map of NSR values for experimenting with the next release.
    """

    video_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="videoScore"), pydantic.Field(alias="videoScore")
    ] = None
    vlq: typing.Optional[float] = pydantic.Field(default=None)
    """
    Score of the Video LQ model.
    """

    vlq_nsr: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="vlqNsr"),
        pydantic.Field(alias="vlqNsr", description="NSR from a headroom model targeting low-quality video sites."),
    ] = None
    """
    NSR from a headroom model targeting low-quality video sites.
    """

    ymyl_news_v2score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="ymylNewsV2Score"), pydantic.Field(alias="ymylNewsV2Score")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
