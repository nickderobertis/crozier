

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .crawler_changerate_multiple_component_distribution import CrawlerChangerateMultipleComponentDistribution


class CrawlerChangerateUrlChangerate(UniversalBaseModel):
    """
    The next available field number is 22. To access the best estimate of change period, please use GetChangePeriod in predict-change-rate.h to select between this and other change period estimates below.
    """

    approximated_posterior: typing_extensions.Annotated[
        typing.Optional[CrawlerChangerateMultipleComponentDistribution],
        FieldMetadata(alias="approximatedPosterior"),
        pydantic.Field(alias="approximatedPosterior", description="The approximated posterior distribution."),
    ] = None
    """
    The approximated posterior distribution.
    """

    average_change_significance: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageChangeSignificance"),
        pydantic.Field(
            alias="averageChangeSignificance",
            description='The "significance" of the average change we saw of this document (from 0 to 1). Influenced by content changes. This can be used for prioritizing the crawl (higher significance first).',
        ),
    ] = None
    """
    The "significance" of the average change we saw of this document (from 0 to 1). Influenced by content changes. This can be used for prioritizing the crawl (higher significance first).
    """

    changeperiod: typing.Optional[int] = pydantic.Field(default=None)
    """
    //////////////////////////////////////////////////////////////////////////// The classic changerate estimation. //////////////////////////////////////////////////////////////////////////// The classic estimate of change period (in seconds). It is computed by inserted a "fake" change and no-change interval as a prior distribution. This field is generally not used and should NOT be accessed directly. See above for correct method for determining the change period estimate.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    The confidence (between 0 and 1) in the changeperiod guess.
    """

    global_based_change_period: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="globalBasedChangePeriod"),
        pydantic.Field(
            alias="globalBasedChangePeriod",
            description="//////////////////////////////////////////////////////////////////////////// The changerate estimation based on the global prior. //////////////////////////////////////////////////////////////////////////// The global-based changeperiod. This is our estimate (in seconds) for the average time between changes. It is computed using the new prior method based on global_based_prior_period and the global_based_prior_strength specified below. This is used for computing pattern priors. Use pattern_based_change_period or changeperiod fields for all other purposes.",
        ),
    ] = None
    """
    //////////////////////////////////////////////////////////////////////////// The changerate estimation based on the global prior. //////////////////////////////////////////////////////////////////////////// The global-based changeperiod. This is our estimate (in seconds) for the average time between changes. It is computed using the new prior method based on global_based_prior_period and the global_based_prior_strength specified below. This is used for computing pattern priors. Use pattern_based_change_period or changeperiod fields for all other purposes.
    """

    global_based_change_period_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="globalBasedChangePeriodConfidence"),
        pydantic.Field(
            alias="globalBasedChangePeriodConfidence",
            description="The 'confidence' of the global-based changeperiod. This is the n-th root of the posterior evaluated at MAP point, where n is the number of history intervals. For now, it is hard to interpret the meaning of the absolute values of 'average' posterior cross different sets of data.",
        ),
    ] = None
    """
    The 'confidence' of the global-based changeperiod. This is the n-th root of the posterior evaluated at MAP point, where n is the number of history intervals. For now, it is hard to interpret the meaning of the absolute values of 'average' posterior cross different sets of data.
    """

    global_based_prior_period: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="globalBasedPriorPeriod"),
        pydantic.Field(
            alias="globalBasedPriorPeriod",
            description="The 2 parameters below specify the prior employed in calculating the global_based_change_period. These values are precomputed through an offline analysis and specified via flags.",
        ),
    ] = None
    """
    The 2 parameters below specify the prior employed in calculating the global_based_change_period. These values are precomputed through an offline analysis and specified via flags.
    """

    global_based_prior_strength: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="globalBasedPriorStrength"),
        pydantic.Field(alias="globalBasedPriorStrength"),
    ] = None
    last_change_significance: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="lastChangeSignificance"),
        pydantic.Field(
            alias="lastChangeSignificance",
            description='The "significance" of the last change we saw of this document (from 0 to 1). Influenced by content changes, etc. This can be used for prioritizing the crawl (higher significance first).',
        ),
    ] = None
    """
    The "significance" of the last change we saw of this document (from 0 to 1). Influenced by content changes, etc. This can be used for prioritizing the crawl (higher significance first).
    """

    last_changed: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastChanged"),
        pydantic.Field(
            alias="lastChanged",
            description="The last time (unix timestamp) we saw a changed copy of the document. Provided iff we have seen the page change.",
        ),
    ] = None
    """
    The last time (unix timestamp) we saw a changed copy of the document. Provided iff we have seen the page change.
    """

    last_fetched: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastFetched"),
        pydantic.Field(
            alias="lastFetched", description="The last time (unix timestamp) we saw a fetched copy of the document."
        ),
    ] = None
    """
    The last time (unix timestamp) we saw a fetched copy of the document.
    """

    num_intervals: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numIntervals"),
        pydantic.Field(
            alias="numIntervals",
            description="The number of intervals we've seen for this document (where an interval is two different versions).",
        ),
    ] = None
    """
    The number of intervals we've seen for this document (where an interval is two different versions).
    """

    pattern_based_change_period: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="patternBasedChangePeriod"),
        pydantic.Field(
            alias="patternBasedChangePeriod",
            description="//////////////////////////////////////////////////////////////////////////// The changerate estimation based on the pattern prior. //////////////////////////////////////////////////////////////////////////// The pattern-based changeperiod. This is our estimate (in seconds) for the average time between changes. It is calculated based on the pattern_based_prior_period and pattern_based_prior_strength below. This quantity will eventually replace the old changeperiod calculation.",
        ),
    ] = None
    """
    //////////////////////////////////////////////////////////////////////////// The changerate estimation based on the pattern prior. //////////////////////////////////////////////////////////////////////////// The pattern-based changeperiod. This is our estimate (in seconds) for the average time between changes. It is calculated based on the pattern_based_prior_period and pattern_based_prior_strength below. This quantity will eventually replace the old changeperiod calculation.
    """

    pattern_based_change_period_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="patternBasedChangePeriodConfidence"),
        pydantic.Field(
            alias="patternBasedChangePeriodConfidence",
            description="The same as global_based_change_period_confidence, except it is computed using pattern based priors.",
        ),
    ] = None
    """
    The same as global_based_change_period_confidence, except it is computed using pattern based priors.
    """

    pattern_based_lower_change_period: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="patternBasedLowerChangePeriod"),
        pydantic.Field(
            alias="patternBasedLowerChangePeriod",
            description="The lower edge of a confidence interval for the pattern-based change period.",
        ),
    ] = None
    """
    The lower edge of a confidence interval for the pattern-based change period.
    """

    pattern_based_prior_period: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="patternBasedPriorPeriod"),
        pydantic.Field(
            alias="patternBasedPriorPeriod",
            description="The 2 parameters below specify the prior employed in calculating the pattern_based_change_period. These values are calculated in a separate process and looked up based on the URL pattern.",
        ),
    ] = None
    """
    The 2 parameters below specify the prior employed in calculating the pattern_based_change_period. These values are calculated in a separate process and looked up based on the URL pattern.
    """

    pattern_based_prior_strength: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="patternBasedPriorStrength"),
        pydantic.Field(alias="patternBasedPriorStrength"),
    ] = None
    pattern_change_period_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="patternChangePeriodVersion"),
        pydantic.Field(
            alias="patternChangePeriodVersion",
            description="The version number of the algorithm, refer to ChangePeriodVersion for more information.",
        ),
    ] = None
    """
    The version number of the algorithm, refer to ChangePeriodVersion for more information.
    """

    type: typing.Optional[int] = pydantic.Field(default=None)
    """
    //////////////////////////////////////////////////////////////////////////// Basic information of a document. //////////////////////////////////////////////////////////////////////////// The type of the document determined by crawl histories, refer to TYPE for more information.
    """

    ugc_change_period: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ugcChangePeriod"),
        pydantic.Field(
            alias="ugcChangePeriod",
            description="//////////////////////////////////////////////////////////////////////////// The UGC changerate estimation. //////////////////////////////////////////////////////////////////////////// Information on change period generated from user generated content (UGC) change history.",
        ),
    ] = None
    """
    //////////////////////////////////////////////////////////////////////////// The UGC changerate estimation. //////////////////////////////////////////////////////////////////////////// Information on change period generated from user generated content (UGC) change history.
    """

    ugc_change_period_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="ugcChangePeriodConfidence"),
        pydantic.Field(alias="ugcChangePeriodConfidence"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
