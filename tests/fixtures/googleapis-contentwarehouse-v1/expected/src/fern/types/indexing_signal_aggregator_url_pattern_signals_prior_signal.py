

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_signal_aggregator_aggregated_score import IndexingSignalAggregatorAggregatedScore
from .indexing_signal_aggregator_url_pattern_signals_prior_signal_prior_signal_id import (
    IndexingSignalAggregatorUrlPatternSignalsPriorSignalPriorSignalId,
)


class IndexingSignalAggregatorUrlPatternSignalsPriorSignal(UniversalBaseModel):
    """
    This message provides a container for any signal used in scoring, and allows UrlPatternSignals to extend beyond (regexp_)pattern_score and pagerank_score.
    """

    aggregated_score: typing_extensions.Annotated[
        typing.Optional[IndexingSignalAggregatorAggregatedScore],
        FieldMetadata(alias="aggregatedScore"),
        pydantic.Field(alias="aggregatedScore"),
    ] = None
    prior_signal_id: typing_extensions.Annotated[
        typing.Optional[IndexingSignalAggregatorUrlPatternSignalsPriorSignalPriorSignalId],
        FieldMetadata(alias="priorSignalId"),
        pydantic.Field(alias="priorSignalId"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
