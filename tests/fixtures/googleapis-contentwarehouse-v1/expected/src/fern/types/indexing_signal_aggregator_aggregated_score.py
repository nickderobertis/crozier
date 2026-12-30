

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_signal_aggregator_aggregated_score_pattern_layer import (
    IndexingSignalAggregatorAggregatedScorePatternLayer,
)
from .indexing_signal_aggregator_running_mean_and_variance_internal_state import (
    IndexingSignalAggregatorRunningMeanAndVarianceInternalState,
)
from .indexing_signal_aggregator_url_score import IndexingSignalAggregatorUrlScore


class IndexingSignalAggregatorAggregatedScore(UniversalBaseModel):
    """
    Aggregated signal used by NumericSignalAggregator. Next field id: 25
    """

    deviation: typing.Optional[float] = pydantic.Field(default=None)
    """
    A number reflecting the deviation of Url scores.
    """

    m2: typing.Optional[float] = pydantic.Field(default=None)
    """
    State variables for West & Chan variance algorithm used to be stored here directly. Now they are stored inside RunningMeanAndVarianceInternalState.
    """

    max_score_url: typing_extensions.Annotated[
        typing.Optional[IndexingSignalAggregatorUrlScore],
        FieldMetadata(alias="maxScoreUrl"),
        pydantic.Field(alias="maxScoreUrl", description="Input UrlScore with max score."),
    ] = None
    """
    Input UrlScore with max score.
    """

    mean: typing.Optional[float] = None
    mean_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="meanScore"),
        pydantic.Field(
            alias="meanScore",
            description="Overall stats that are only available in final aggregation results. The aggregated score.",
        ),
    ] = None
    """
    Overall stats that are only available in final aggregation results. The aggregated score.
    """

    min_score_url: typing_extensions.Annotated[
        typing.Optional[IndexingSignalAggregatorUrlScore],
        FieldMetadata(alias="minScoreUrl"),
        pydantic.Field(alias="minScoreUrl", description="Input UrlScore with min score."),
    ] = None
    """
    Input UrlScore with min score.
    """

    num_important_urls: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="numImportantUrls"), pydantic.Field(alias="numImportantUrls")
    ] = None
    num_urls_matched: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numUrlsMatched"),
        pydantic.Field(
            alias="numUrlsMatched",
            description="Final Stats that are also available in intermediate output. Number of Urls matching the class.",
        ),
    ] = None
    """
    Final Stats that are also available in intermediate output. Number of Urls matching the class.
    """

    num_urls_with_signal: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numUrlsWithSignal"),
        pydantic.Field(alias="numUrlsWithSignal", description="Not every matching url has a signal."),
    ] = None
    """
    Not every matching url has a signal.
    """

    pattern_layer: typing_extensions.Annotated[
        typing.Optional[IndexingSignalAggregatorAggregatedScorePatternLayer],
        FieldMetadata(alias="patternLayer"),
        pydantic.Field(alias="patternLayer", description="Experimental layer of the corresponding pattern."),
    ] = None
    """
    Experimental layer of the corresponding pattern.
    """

    patterns_used_in_mediation: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="patternsUsedInMediation"),
        pydantic.Field(
            alias="patternsUsedInMediation",
            description="Optionally populated in mediators. A list of patterns that actually contributed to the final mediated signal.",
        ),
    ] = None
    """
    Optionally populated in mediators. A list of patterns that actually contributed to the final mediated signal.
    """

    percentile: typing.Optional[typing.List[float]] = pydantic.Field(default=None)
    """
    Score percentile of matching urls. If present, it has N entries for buckets of roughly equal number of urls. N is specified the aggregation. The value is the min score in that bucket.
    """

    running_mean_and_variance_internal_state: typing_extensions.Annotated[
        typing.Optional[IndexingSignalAggregatorRunningMeanAndVarianceInternalState],
        FieldMetadata(alias="runningMeanAndVarianceInternalState"),
        pydantic.Field(alias="runningMeanAndVarianceInternalState"),
    ] = None
    samples: typing.Optional[typing.List[IndexingSignalAggregatorUrlScore]] = pydantic.Field(default=None)
    """
    Random samples.
    """

    scores: typing.Optional[typing.List[float]] = pydantic.Field(default=None)
    """
    for calculating percentile
    """

    signal_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="signalId"),
        pydantic.Field(
            alias="signalId",
            description="For debugging purposes, this is an id of the signal associated with this AggregatedScore. For pattern score, this may be the length of the pattern.",
        ),
    ] = None
    """
    For debugging purposes, this is an id of the signal associated with this AggregatedScore. For pattern score, this may be the length of the pattern.
    """

    single_url_score: typing_extensions.Annotated[
        typing.Optional[IndexingSignalAggregatorUrlScore],
        FieldMetadata(alias="singleUrlScore"),
        pydantic.Field(
            alias="singleUrlScore",
            description="If this field presents, it is for a single url. No other field should appear.",
        ),
    ] = None
    """
    If this field presents, it is for a single url. No other field should appear.
    """

    total_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalScore"),
        pydantic.Field(alias="totalScore", description="summation varaible used to get mean"),
    ] = None
    """
    summation varaible used to get mean
    """

    total_score_low: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalScoreLow"),
        pydantic.Field(alias="totalScoreLow", description="low-order part of total_score"),
    ] = None
    """
    low-order part of total_score
    """

    total_score_sqr: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalScoreSqr"),
        pydantic.Field(
            alias="totalScoreSqr",
            description="summation variable for calculating deviation note, these are now only used for legacy and debugging purposes",
        ),
    ] = None
    """
    summation variable for calculating deviation note, these are now only used for legacy and debugging purposes
    """

    total_score_sqr_low: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalScoreSqrLow"),
        pydantic.Field(alias="totalScoreSqrLow", description="low order part of total_score_sq"),
    ] = None
    """
    low order part of total_score_sq
    """

    total_weight: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalWeight"),
        pydantic.Field(alias="totalWeight", description="for calculating weighted mean/dev"),
    ] = None
    """
    for calculating weighted mean/dev
    """

    total_weight_low: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalWeightLow"),
        pydantic.Field(alias="totalWeightLow", description="low order part of total_weight"),
    ] = None
    """
    low order part of total_weight
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
