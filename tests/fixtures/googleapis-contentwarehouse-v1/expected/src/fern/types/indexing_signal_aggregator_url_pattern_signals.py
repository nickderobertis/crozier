

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_signal_aggregator_age_weighted_coverage_data import IndexingSignalAggregatorAgeWeightedCoverageData
from .indexing_signal_aggregator_aggregated_score import IndexingSignalAggregatorAggregatedScore
from .indexing_signal_aggregator_scc_data import IndexingSignalAggregatorSccData
from .indexing_signal_aggregator_url_pattern_signals_prior_signal import (
    IndexingSignalAggregatorUrlPatternSignalsPriorSignal,
)


class IndexingSignalAggregatorUrlPatternSignals(UniversalBaseModel):
    """
    Contains only the signals necessary to perform per-URL click prediction. Used by Index Selection for scoring. NEXT ID TO USE: 7
    """

    coverage: typing.Optional[IndexingSignalAggregatorAgeWeightedCoverageData] = None
    pagerank_score: typing_extensions.Annotated[
        typing.Optional[IndexingSignalAggregatorAggregatedScore],
        FieldMetadata(alias="pagerankScore"),
        pydantic.Field(alias="pagerankScore"),
    ] = None
    pattern_score: typing_extensions.Annotated[
        typing.Optional[IndexingSignalAggregatorAggregatedScore],
        FieldMetadata(alias="patternScore"),
        pydantic.Field(alias="patternScore"),
    ] = None
    prior_signal: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexingSignalAggregatorUrlPatternSignalsPriorSignal]],
        FieldMetadata(alias="priorSignal"),
        pydantic.Field(alias="priorSignal"),
    ] = None
    regexp_pattern_score: typing_extensions.Annotated[
        typing.Optional[IndexingSignalAggregatorAggregatedScore],
        FieldMetadata(alias="regexpPatternScore"),
        pydantic.Field(alias="regexpPatternScore"),
    ] = None
    scc_data: typing_extensions.Annotated[
        typing.Optional[IndexingSignalAggregatorSccData],
        FieldMetadata(alias="sccData"),
        pydantic.Field(alias="sccData"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
