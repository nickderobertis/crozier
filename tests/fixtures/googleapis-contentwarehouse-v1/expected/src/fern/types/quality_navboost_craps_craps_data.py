

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .quality_navboost_craps_aging_data import QualityNavboostCrapsAgingData
from .quality_navboost_craps_craps_click_signals import QualityNavboostCrapsCrapsClickSignals
from .quality_navboost_craps_craps_device import QualityNavboostCrapsCrapsDevice
from .quality_navboost_craps_feature_craps_data import QualityNavboostCrapsFeatureCrapsData
from .quality_navboost_craps_stats_with_weights_proto import QualityNavboostCrapsStatsWithWeightsProto


class QualityNavboostCrapsCrapsData(UniversalBaseModel):
    """
    NEXT TAG: 28
    """

    aging_counts: typing_extensions.Annotated[
        typing.Optional[QualityNavboostCrapsAgingData],
        FieldMetadata(alias="agingCounts"),
        pydantic.Field(
            alias="agingCounts",
            description="Contains counter for Aging signal (go/freshness-aging). It's used internally by Craps/Aging pipeline.",
        ),
    ] = None
    """
    Contains counter for Aging signal (go/freshness-aging). It's used internally by Craps/Aging pipeline.
    """

    bad_clicks: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="badClicks"), pydantic.Field(alias="badClicks")
    ] = None
    clicks: typing.Optional[float] = None
    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    The two-letter uppercase country slice of the CrapsData. Examples: "US", "FR", "BR"
    """

    device: typing.Optional[QualityNavboostCrapsCrapsDevice] = pydantic.Field(default=None)
    """
    The device interface and os slice of the CrapsData.
    """

    features: typing.Optional[typing.List[QualityNavboostCrapsFeatureCrapsData]] = pydantic.Field(default=None)
    """
    Contains CrapsClickSignals for specific features. (i.e. for mobile, US, metro id - 123")
    """

    good_clicks: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="goodClicks"), pydantic.Field(alias="goodClicks")
    ] = None
    impressions: typing.Optional[float] = pydantic.Field(default=None)
    """
    These fields may become legacy fields; we may retire them and use the squashed field (below) instead, to allow for some nesting.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    The language slice of the CrapsData. Examples: "en", "fr", "pt-BR",
    """

    last_longest_clicks: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="lastLongestClicks"),
        pydantic.Field(
            alias="lastLongestClicks",
            description="The number of clicks that were last and longest in related user queries.",
        ),
    ] = None
    """
    The number of clicks that were last and longest in related user queries.
    """

    mobile_data: typing_extensions.Annotated[
        typing.Optional["QualityNavboostCrapsCrapsData"],
        FieldMetadata(alias="mobileData"),
        pydantic.Field(
            alias="mobileData",
            description="DO NOT USE: Use the above mobile_signals fields instead. DO NOT REMOVE: Field is present in legacy protos in golden tests.",
        ),
    ] = None
    """
    DO NOT USE: Use the above mobile_signals fields instead. DO NOT REMOVE: Field is present in legacy protos in golden tests.
    """

    mobile_signals: typing_extensions.Annotated[
        typing.Optional[QualityNavboostCrapsCrapsClickSignals],
        FieldMetadata(alias="mobileSignals"),
        pydantic.Field(
            alias="mobileSignals",
            description="The portion of this CrapsData aggregated on data from tier 1/2 mobile interfaces in QSessions.",
        ),
    ] = None
    """
    The portion of this CrapsData aggregated on data from tier 1/2 mobile interfaces in QSessions.
    """

    packed_ip_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="packedIpAddress"),
        pydantic.Field(
            alias="packedIpAddress",
            description="Contains a packed string in network byte order, as expected by CrapsIpPrior. Only populated if we looked up the ip_prior_bad_fraction at retrieval time.",
        ),
    ] = None
    """
    Contains a packed string in network byte order, as expected by CrapsIpPrior. Only populated if we looked up the ip_prior_bad_fraction at retrieval time.
    """

    pattern_level: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="patternLevel"),
        pydantic.Field(
            alias="patternLevel",
            description='Level of pattern. More general patterns get higher values. For URL patterns this field = 0. For example, if we have "http://abc.def.ghi/xyz.html" level 0 pattern will be "http://abc.def.ghi/xyz.html" level 1 pattern will be "p://abc.def.ghi" level 2 pattern will be "p://def.ghi"',
        ),
    ] = None
    """
    Level of pattern. More general patterns get higher values. For URL patterns this field = 0. For example, if we have "http://abc.def.ghi/xyz.html" level 0 pattern will be "http://abc.def.ghi/xyz.html" level 1 pattern will be "p://abc.def.ghi" level 2 pattern will be "p://def.ghi"
    """

    pattern_scc_stats: typing_extensions.Annotated[
        typing.Optional[QualityNavboostCrapsStatsWithWeightsProto],
        FieldMetadata(alias="patternSccStats"),
        pydantic.Field(
            alias="patternSccStats",
            description="For pattern data, this will contain stats of the SCC's of the individual urls contributing to the pattern.",
        ),
    ] = None
    """
    For pattern data, this will contain stats of the SCC's of the individual urls contributing to the pattern.
    """

    query: typing.Optional[str] = None
    slice_tag: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sliceTag"),
        pydantic.Field(
            alias="sliceTag",
            description="This field can be used by the craps pipeline to slice up signals by various attributes such as device type, country, locale etc. The slice_tag can be an arbitrary string, and the CrapsData values for each slice_tag are aggregated separately, together with the default empty slice_tag.",
        ),
    ] = None
    """
    This field can be used by the craps pipeline to slice up signals by various attributes such as device type, country, locale etc. The slice_tag can be an arbitrary string, and the CrapsData values for each slice_tag are aggregated separately, together with the default empty slice_tag.
    """

    squashed: typing.Optional[QualityNavboostCrapsCrapsClickSignals] = pydantic.Field(default=None)
    """
    Not used yet - we will probably move the impressions / clicks / good_clicks bad clicks / last longest clicks into here from top level, and rename those fields to legacy.
    """

    unscaled_ip_prior_bad_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="unscaledIpPriorBadFraction"),
        pydantic.Field(
            alias="unscaledIpPriorBadFraction",
            description="Used to assign a prior based on IP address. See quality/navboost/craps/craps-ip-prior.h. This value is prior to the linear transformation (scaling / offset / min / max) that's applied in craps-penalty.cc.",
        ),
    ] = None
    """
    Used to assign a prior based on IP address. See quality/navboost/craps/craps-ip-prior.h. This value is prior to the linear transformation (scaling / offset / min / max) that's applied in craps-penalty.cc.
    """

    unsquashed: typing.Optional[QualityNavboostCrapsCrapsClickSignals] = pydantic.Field(default=None)
    """
    We will start using this one for the retuning rollout.
    """

    unsquashed_mobile_signals: typing_extensions.Annotated[
        typing.Optional[QualityNavboostCrapsCrapsClickSignals],
        FieldMetadata(alias="unsquashedMobileSignals"),
        pydantic.Field(alias="unsquashedMobileSignals"),
    ] = None
    url: typing.Optional[str] = None
    voter_token_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="voterTokenCount"),
        pydantic.Field(
            alias="voterTokenCount",
            description="The number of distinct voter tokens (a lower bound on the number of distinct users that contributed to the entry, used for privacy-related filtering).",
        ),
    ] = None
    """
    The number of distinct voter tokens (a lower bound on the number of distinct users that contributed to the entry, used for privacy-related filtering).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(QualityNavboostCrapsCrapsData)
